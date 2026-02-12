"""
Human behavior simulation for realistic web scraping.
"""

import time
import random
import math
from typing import Optional, Tuple, List
from dataclasses import dataclass


@dataclass
class MousePosition:
    """Represents a mouse position"""
    x: int
    y: int


class HumanBehaviorSimulator:
    """
    Simulates human-like behavior patterns for web scraping.
    
    Includes:
    - Realistic delays and timing
    - Mouse movement patterns
    - Scrolling behavior
    - Reading time simulation
    """
    
    def __init__(self, config):
        """
        Initialize behavior simulator.
        
        Args:
            config: ConfigManager instance
        """
        self.config = config
        self.last_action_time = time.time()
        self.current_mouse_pos = MousePosition(0, 0)
        
    def human_delay(self, min_delay: Optional[float] = None, max_delay: Optional[float] = None) -> float:
        """
        Generate human-like delay with natural variation.
        
        Args:
            min_delay: Minimum delay in seconds
            max_delay: Maximum delay in seconds
            
        Returns:
            Delay duration in seconds
        """
        if min_delay is None:
            min_delay = self.config.get('behavior.delays.min', 2)
        if max_delay is None:
            max_delay = self.config.get('behavior.delays.max', 8)
            
        # Use normal distribution for more realistic timing
        mean = (min_delay + max_delay) / 2
        std_dev = (max_delay - min_delay) / 6  # 99.7% within range
        
        delay = random.normalvariate(mean, std_dev)
        delay = max(min_delay, min(max_delay, delay))  # Clamp to range
        
        time.sleep(delay)
        self.last_action_time = time.time()
        
        return delay
        
    def simulate_reading_time(self, content_length: int, base_wpm: int = 200) -> float:
        """
        Simulate time spent reading content based on length.
        
        Args:
            content_length: Length of content in characters
            base_wpm: Base reading speed in words per minute
            
        Returns:
            Reading time in seconds
        """
        if not self.config.get('behavior.simulate_reading', True):
            return 0
            
        # Estimate word count (average 5 characters per word)
        word_count = content_length / 5
        
        # Add variation to reading speed (±50 WPM)
        wpm = base_wpm + random.randint(-50, 50)
        wpm = max(100, wpm)  # Minimum reading speed
        
        # Calculate reading time
        reading_time = (word_count / wpm) * 60
        
        # Add some randomness and cap maximum time
        reading_time *= random.uniform(0.7, 1.3)
        reading_time = min(reading_time, 30)  # Max 30 seconds
        
        return reading_time
        
    def generate_scroll_pattern(self, page_height: int, viewport_height: int) -> List[int]:
        """
        Generate realistic scrolling pattern.
        
        Args:
            page_height: Total page height in pixels
            viewport_height: Viewport height in pixels
            
        Returns:
            List of scroll positions
        """
        if not self.config.get('behavior.scrolling', True):
            return [0]
            
        scroll_positions = [0]  # Start at top
        current_pos = 0
        
        while current_pos < page_height - viewport_height:
            # Variable scroll distance (100-500 pixels)
            scroll_distance = random.randint(100, 500)
            
            # Sometimes scroll back up a bit (human behavior)
            if random.random() < 0.1:  # 10% chance
                scroll_distance = -random.randint(50, 200)
                
            current_pos = max(0, current_pos + scroll_distance)
            current_pos = min(page_height - viewport_height, current_pos)
            
            scroll_positions.append(current_pos)
            
        return scroll_positions
        
    def generate_mouse_path(self, start: MousePosition, end: MousePosition, 
                          num_points: int = 10) -> List[MousePosition]:
        """
        Generate realistic mouse movement path between two points.
        
        Args:
            start: Starting mouse position
            end: Ending mouse position
            num_points: Number of intermediate points
            
        Returns:
            List of mouse positions forming a path
        """
        if not self.config.get('behavior.mouse_movements', True):
            return [start, end]
            
        path = [start]
        
        for i in range(1, num_points):
            # Linear interpolation with some randomness
            t = i / num_points
            
            # Add bezier curve effect for more natural movement
            control_x = (start.x + end.x) / 2 + random.randint(-50, 50)
            control_y = (start.y + end.y) / 2 + random.randint(-50, 50)
            
            # Quadratic bezier curve
            x = (1-t)**2 * start.x + 2*(1-t)*t * control_x + t**2 * end.x
            y = (1-t)**2 * start.y + 2*(1-t)*t * control_y + t**2 * end.y
            
            # Add small random variations
            x += random.randint(-5, 5)
            y += random.randint(-5, 5)
            
            path.append(MousePosition(int(x), int(y)))
            
        path.append(end)
        return path
        
    def simulate_typing_speed(self, text: str) -> List[Tuple[str, float]]:
        """
        Generate realistic typing pattern with delays.
        
        Args:
            text: Text to type
            
        Returns:
            List of (character, delay) tuples
        """
        typing_pattern = []
        base_delay = 0.1  # Base delay between keystrokes
        
        for i, char in enumerate(text):
            # Vary typing speed based on character type
            if char == ' ':
                delay = base_delay * random.uniform(1.5, 2.5)  # Longer pause for spaces
            elif char in '.,!?;:':
                delay = base_delay * random.uniform(2.0, 3.0)  # Pause for punctuation
            elif char.isupper():
                delay = base_delay * random.uniform(1.2, 1.8)  # Slight pause for capitals
            else:
                delay = base_delay * random.uniform(0.8, 1.2)  # Normal characters
                
            # Occasional longer pauses (thinking)
            if random.random() < 0.05:  # 5% chance
                delay *= random.uniform(3, 8)
                
            typing_pattern.append((char, delay))
            
        return typing_pattern
        
    def should_take_break(self, actions_count: int, session_duration: float) -> bool:
        """
        Determine if a break should be taken based on activity.
        
        Args:
            actions_count: Number of actions performed
            session_duration: Duration of current session in seconds
            
        Returns:
            True if a break should be taken
        """
        # Take break every 50-100 actions
        if actions_count > 0 and actions_count % random.randint(50, 100) == 0:
            return True
            
        # Take break every 10-20 minutes
        if session_duration > random.randint(600, 1200):  # 10-20 minutes
            return True
            
        return False
        
    def take_break(self, min_duration: float = 30, max_duration: float = 300):
        """
        Take a break with human-like duration.
        
        Args:
            min_duration: Minimum break duration in seconds
            max_duration: Maximum break duration in seconds
        """
        break_duration = random.uniform(min_duration, max_duration)
        
        # Log the break
        import logging
        logger = logging.getLogger(__name__)
        logger.info(f"Taking break for {break_duration:.1f} seconds")
        
        time.sleep(break_duration)
        
    def get_category_delay(self) -> float:
        """Get delay between processing categories"""
        base_delay = self.config.get('behavior.delays.between_categories', 10)
        return random.uniform(base_delay * 0.8, base_delay * 1.2)
        
    def simulate_distraction(self) -> bool:
        """
        Randomly simulate human distraction (longer pause).
        
        Returns:
            True if distraction occurred
        """
        if random.random() < 0.02:  # 2% chance
            distraction_time = random.uniform(5, 30)
            time.sleep(distraction_time)
            return True
        return False
        
    def get_error_recovery_delay(self, attempt: int) -> float:
        """
        Get delay for error recovery based on attempt number.
        
        Args:
            attempt: Current retry attempt (1-based)
            
        Returns:
            Delay in seconds
        """
        base_delays = self.config.get('error_handling.retry_delays', [5, 15, 30])
        
        if attempt <= len(base_delays):
            base_delay = base_delays[attempt - 1]
        else:
            base_delay = base_delays[-1]  # Use last delay for further attempts
            
        # Add human-like variation
        return base_delay * random.uniform(0.8, 1.2)
