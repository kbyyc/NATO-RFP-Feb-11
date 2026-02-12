"""
Adaptive rate limiting for respectful web scraping.
"""

import time
import threading
from collections import deque
from typing import Optional, Dict, Any
from dataclasses import dataclass, field
from datetime import datetime, timedelta


@dataclass
class RequestMetrics:
    """Metrics for tracking request performance"""
    timestamp: float
    response_time: float
    status_code: int
    success: bool
    url: str = ""


class AdaptiveRateLimiter:
    """
    Adaptive rate limiter that adjusts request frequency based on server response.
    
    Features:
    - Configurable base rate limiting
    - Adaptive throttling based on server performance
    - Circuit breaker for server errors
    - Concurrent request limiting
    """
    
    def __init__(self, config):
        """
        Initialize rate limiter.
        
        Args:
            config: ConfigManager instance
        """
        self.config = config
        self.lock = threading.Lock()
        
        # Request tracking
        self.request_history: deque = deque(maxlen=1000)
        self.last_request_time = 0
        
        # Rate limiting settings
        self.base_requests_per_minute = config.get('rate_limiting.requests_per_minute', 12)
        self.adaptive_enabled = config.get('rate_limiting.adaptive', True)
        self.respect_server_load = config.get('rate_limiting.respect_server_load', True)
        self.max_concurrent = config.get('rate_limiting.max_concurrent', 1)
        
        # Adaptive throttling state
        self.current_multiplier = 1.0
        self.consecutive_errors = 0
        self.circuit_breaker_open = False
        self.circuit_breaker_reset_time = None
        
        # Concurrent request tracking
        self.active_requests = 0
        
    def wait_for_rate_limit(self) -> float:
        """
        Wait for rate limit compliance.
        
        Returns:
            Actual wait time in seconds
        """
        with self.lock:
            current_time = time.time()
            
            # Check circuit breaker
            if self._is_circuit_breaker_open():
                wait_time = self._get_circuit_breaker_wait()
                if wait_time > 0:
                    time.sleep(wait_time)
                    return wait_time
                    
            # Calculate minimum delay between requests
            base_delay = 60.0 / self.base_requests_per_minute
            adjusted_delay = base_delay * self.current_multiplier
            
            # Calculate time since last request
            time_since_last = current_time - self.last_request_time
            
            # Wait if necessary
            if time_since_last < adjusted_delay:
                wait_time = adjusted_delay - time_since_last
                time.sleep(wait_time)
                self.last_request_time = time.time()
                return wait_time
            else:
                self.last_request_time = current_time
                return 0.0
                
    def can_make_request(self) -> bool:
        """
        Check if a request can be made without waiting.
        
        Returns:
            True if request can be made immediately
        """
        with self.lock:
            # Check circuit breaker
            if self._is_circuit_breaker_open():
                return False
                
            # Check concurrent request limit
            if self.active_requests >= self.max_concurrent:
                return False
                
            # Check rate limit
            current_time = time.time()
            base_delay = 60.0 / self.base_requests_per_minute
            adjusted_delay = base_delay * self.current_multiplier
            time_since_last = current_time - self.last_request_time
            
            return time_since_last >= adjusted_delay
            
    def record_request_start(self, url: str = "") -> str:
        """
        Record the start of a request.
        
        Args:
            url: URL being requested
            
        Returns:
            Request ID for tracking
        """
        with self.lock:
            self.active_requests += 1
            request_id = f"req_{int(time.time() * 1000)}_{self.active_requests}"
            
            # Store request start info if needed for tracking
            return request_id
            
    def record_request_end(self, request_id: str, response_time: float, 
                          status_code: int, success: bool, url: str = ""):
        """
        Record the completion of a request and update adaptive settings.
        
        Args:
            request_id: Request ID from record_request_start
            response_time: Response time in seconds
            status_code: HTTP status code
            success: Whether request was successful
            url: URL that was requested
        """
        with self.lock:
            self.active_requests = max(0, self.active_requests - 1)
            
            # Record metrics
            metrics = RequestMetrics(
                timestamp=time.time(),
                response_time=response_time,
                status_code=status_code,
                success=success,
                url=url
            )
            self.request_history.append(metrics)
            
            # Update adaptive throttling
            if self.adaptive_enabled:
                self._update_adaptive_throttling(metrics)
                
    def _update_adaptive_throttling(self, metrics: RequestMetrics):
        """Update adaptive throttling based on request metrics"""
        if not self.respect_server_load:
            return
            
        # Handle errors
        if not metrics.success or metrics.status_code >= 500:
            self.consecutive_errors += 1
            
            # Increase throttling on errors
            if self.consecutive_errors >= 3:
                self.current_multiplier = min(self.current_multiplier * 1.5, 5.0)
                
            # Open circuit breaker on too many errors
            if self.consecutive_errors >= 5:
                self._open_circuit_breaker()
                
        else:
            # Reset error count on success
            if self.consecutive_errors > 0:
                self.consecutive_errors = 0
                
            # Adjust based on response time
            if metrics.response_time > 5.0:  # Slow response
                self.current_multiplier = min(self.current_multiplier * 1.2, 3.0)
            elif metrics.response_time < 1.0:  # Fast response
                self.current_multiplier = max(self.current_multiplier * 0.95, 0.5)
                
    def _is_circuit_breaker_open(self) -> bool:
        """Check if circuit breaker is open"""
        if not self.circuit_breaker_open:
            return False
            
        # Check if it's time to reset
        if (self.circuit_breaker_reset_time and 
            time.time() >= self.circuit_breaker_reset_time):
            self._close_circuit_breaker()
            return False
            
        return True
        
    def _open_circuit_breaker(self):
        """Open circuit breaker to prevent requests"""
        self.circuit_breaker_open = True
        self.circuit_breaker_reset_time = time.time() + 300  # 5 minutes
        
        import logging
        logger = logging.getLogger(__name__)
        logger.warning("Circuit breaker opened due to consecutive errors")
        
    def _close_circuit_breaker(self):
        """Close circuit breaker and reset state"""
        self.circuit_breaker_open = False
        self.circuit_breaker_reset_time = None
        self.consecutive_errors = 0
        self.current_multiplier = 1.0
        
        import logging
        logger = logging.getLogger(__name__)
        logger.info("Circuit breaker closed, resuming normal operation")
        
    def _get_circuit_breaker_wait(self) -> float:
        """Get wait time for circuit breaker"""
        if not self.circuit_breaker_reset_time:
            return 0.0
            
        wait_time = self.circuit_breaker_reset_time - time.time()
        return max(0.0, wait_time)
        
    def get_current_rate(self) -> float:
        """
        Get current effective request rate.
        
        Returns:
            Current requests per minute
        """
        return self.base_requests_per_minute / self.current_multiplier
        
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get rate limiter statistics.
        
        Returns:
            Dictionary with current statistics
        """
        with self.lock:
            recent_requests = [
                r for r in self.request_history 
                if time.time() - r.timestamp < 300  # Last 5 minutes
            ]
            
            if recent_requests:
                avg_response_time = sum(r.response_time for r in recent_requests) / len(recent_requests)
                success_rate = sum(1 for r in recent_requests if r.success) / len(recent_requests)
            else:
                avg_response_time = 0.0
                success_rate = 1.0
                
            return {
                'current_rate': self.get_current_rate(),
                'base_rate': self.base_requests_per_minute,
                'multiplier': self.current_multiplier,
                'active_requests': self.active_requests,
                'circuit_breaker_open': self.circuit_breaker_open,
                'consecutive_errors': self.consecutive_errors,
                'recent_requests': len(recent_requests),
                'avg_response_time': avg_response_time,
                'success_rate': success_rate
            }
            
    def reset(self):
        """Reset rate limiter state"""
        with self.lock:
            self.request_history.clear()
            self.current_multiplier = 1.0
            self.consecutive_errors = 0
            self.circuit_breaker_open = False
            self.circuit_breaker_reset_time = None
            self.active_requests = 0
            self.last_request_time = 0


class RateLimitContext:
    """Context manager for rate-limited requests"""
    
    def __init__(self, rate_limiter: AdaptiveRateLimiter, url: str = ""):
        self.rate_limiter = rate_limiter
        self.url = url
        self.request_id = None
        self.start_time = None
        
    def __enter__(self):
        # Wait for rate limit
        self.rate_limiter.wait_for_rate_limit()
        
        # Record request start
        self.request_id = self.rate_limiter.record_request_start(self.url)
        self.start_time = time.time()
        
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.request_id and self.start_time:
            response_time = time.time() - self.start_time
            success = exc_type is None
            status_code = 200 if success else 500
            
            self.rate_limiter.record_request_end(
                self.request_id, response_time, status_code, success, self.url
            )
