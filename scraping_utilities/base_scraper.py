"""
Base scraper class providing common functionality for all scraping utilities.
"""

import os
import time
import logging
import yaml
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from datetime import datetime

from .config_manager import ConfigManager
from .human_behavior import HumanBehaviorSimulator
from .rate_limiter import AdaptiveRateLimiter


@dataclass
class ScrapingResult:
    """Results from a scraping session"""
    total_files: int = 0
    successful_downloads: int = 0
    failed_downloads: int = 0
    download_folder: str = ""
    session_duration: float = 0.0
    categories_processed: List[str] = None
    errors: List[str] = None
    
    def __post_init__(self):
        if self.categories_processed is None:
            self.categories_processed = []
        if self.errors is None:
            self.errors = []


class BaseScraper(ABC):
    """
    Base class for all document scraping utilities.
    
    Provides common functionality including:
    - Configuration management
    - Human behavior simulation
    - Rate limiting
    - Logging and error handling
    - File organization
    """
    
    def __init__(self, config_file: Optional[str] = None, **kwargs):
        """
        Initialize the base scraper.
        
        Args:
            config_file: Path to YAML configuration file
            **kwargs: Additional configuration options
        """
        self.config = ConfigManager(config_file, **kwargs)
        self.behavior_sim = HumanBehaviorSimulator(self.config)
        self.rate_limiter = AdaptiveRateLimiter(self.config)
        
        # Setup logging
        self.setup_logging()
        
        # Initialize session tracking
        self.session_start_time = None
        self.result = ScrapingResult()
        
        # Create download directory
        self.setup_download_directory()
        
    def setup_logging(self):
        """Setup logging configuration"""
        log_level = getattr(logging, self.config.get('logging.level', 'INFO').upper())
        log_format = self.config.get('logging.format', 
                                   '%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        
        # Create logs directory
        log_dir = Path(self.config.get('logging.directory', './logs'))
        log_dir.mkdir(exist_ok=True)
        
        # Setup file handler
        log_file = log_dir / f"scraping_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        
        logging.basicConfig(
            level=log_level,
            format=log_format,
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger(self.__class__.__name__)
        self.logger.info(f"Initialized {self.__class__.__name__} with config: {self.config.config_file}")
        
    def setup_download_directory(self):
        """Create and organize download directory structure"""
        base_folder = self.config.get('download.folder', './downloads')
        site_name = self.config.get('site.name', 'documents').lower().replace(' ', '_')
        
        self.download_folder = Path(base_folder) / site_name
        self.download_folder.mkdir(parents=True, exist_ok=True)
        
        # Create category subfolders if organized by category
        if self.config.get('download.organize_by_category', True):
            categories = self.config.get('site.categories', [])
            for category in categories:
                category_folder = self.download_folder / self.sanitize_filename(category)
                category_folder.mkdir(exist_ok=True)
                
        self.result.download_folder = str(self.download_folder)
        self.logger.info(f"Download directory: {self.download_folder}")
        
    def sanitize_filename(self, filename: str) -> str:
        """Sanitize filename for safe file system usage"""
        # Remove or replace invalid characters
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
            
        # Remove extra whitespace and limit length
        filename = filename.strip()[:200]
        
        return filename
        
    def get_category_folder(self, category: str) -> Path:
        """Get the folder path for a specific category"""
        if self.config.get('download.organize_by_category', True):
            return self.download_folder / self.sanitize_filename(category)
        return self.download_folder
        
    def start_session(self):
        """Start a scraping session"""
        self.session_start_time = time.time()
        self.result = ScrapingResult()
        self.logger.info("Starting scraping session")
        
    def end_session(self):
        """End a scraping session and calculate results"""
        if self.session_start_time:
            self.result.session_duration = time.time() - self.session_start_time
            
        self.logger.info(f"Session completed: {self.result.successful_downloads} successful, "
                        f"{self.result.failed_downloads} failed, "
                        f"Duration: {self.result.session_duration:.2f}s")
        
    def record_download_success(self, filename: str, category: str = ""):
        """Record a successful download"""
        self.result.successful_downloads += 1
        self.result.total_files += 1
        if category and category not in self.result.categories_processed:
            self.result.categories_processed.append(category)
        self.logger.info(f"Downloaded: {filename}")
        
    def record_download_failure(self, filename: str, error: str):
        """Record a failed download"""
        self.result.failed_downloads += 1
        self.result.total_files += 1
        self.result.errors.append(f"{filename}: {error}")
        self.logger.error(f"Failed to download {filename}: {error}")
        
    def should_download_file(self, filename: str, file_size: Optional[int] = None) -> bool:
        """Check if a file should be downloaded based on configuration"""
        # Check file size limits
        max_size = self.config.get('download.max_file_size')
        if max_size and file_size:
            max_bytes = self._parse_size_string(max_size)
            if file_size > max_bytes:
                self.logger.warning(f"Skipping {filename}: size {file_size} exceeds limit {max_size}")
                return False
                
        # Check file type filters
        allowed_types = self.config.get('download.allowed_file_types', [])
        if allowed_types:
            file_ext = Path(filename).suffix.lower()
            if file_ext not in allowed_types:
                self.logger.debug(f"Skipping {filename}: type {file_ext} not in allowed types")
                return False
                
        # Check if file already exists
        if self.config.get('download.skip_existing', True):
            # This would need to be implemented by subclasses based on their file organization
            pass
            
        return True
        
    def _parse_size_string(self, size_str: str) -> int:
        """Parse size string like '100MB' to bytes"""
        size_str = size_str.upper().strip()
        
        multipliers = {
            'B': 1,
            'KB': 1024,
            'MB': 1024**2,
            'GB': 1024**3
        }
        
        for suffix, multiplier in multipliers.items():
            if size_str.endswith(suffix):
                number = float(size_str[:-len(suffix)])
                return int(number * multiplier)
                
        # Default to bytes if no suffix
        return int(size_str)
        
    @abstractmethod
    def scrape_documents(self, url: str) -> ScrapingResult:
        """
        Main scraping method to be implemented by subclasses.
        
        Args:
            url: The URL to scrape documents from
            
        Returns:
            ScrapingResult with session statistics and results
        """
        pass
        
    @abstractmethod
    def cleanup(self):
        """Cleanup resources (browser instances, sessions, etc.)"""
        pass
        
    def __enter__(self):
        """Context manager entry"""
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit with cleanup"""
        self.cleanup()
        if exc_type:
            self.logger.error(f"Exception during scraping: {exc_val}")
        self.end_session()
