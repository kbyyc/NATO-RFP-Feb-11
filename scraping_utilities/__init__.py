"""
Human-Like Document Scraping Utilities

A collection of reusable utilities for methodically downloading public documents
while mimicking authorized human behavior patterns.
"""

from .base_scraper import BaseScraper
from .selenium_scraper import SeleniumScraper
from .playwright_scraper import PlaywrightScraper
from .requests_scraper import RequestsScraper
from .config_manager import ConfigManager
from .human_behavior import HumanBehaviorSimulator
from .rate_limiter import AdaptiveRateLimiter

__version__ = "1.0.0"
__author__ = "Document Scraping Utilities"

__all__ = [
    "BaseScraper",
    "SeleniumScraper", 
    "PlaywrightScraper",
    "RequestsScraper",
    "ConfigManager",
    "HumanBehaviorSimulator",
    "AdaptiveRateLimiter"
]
