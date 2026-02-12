"""
Selenium-based scraper with maximum human behavior simulation.
"""

import os
import time
import random
from pathlib import Path
from typing import List, Dict, Optional, Any
from urllib.parse import urljoin, urlparse

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, WebDriverException

try:
    import undetected_chromedriver as uc
    UNDETECTED_AVAILABLE = True
except ImportError:
    UNDETECTED_AVAILABLE = False

from .base_scraper import BaseScraper, ScrapingResult
from .rate_limiter import RateLimitContext


class SeleniumScraper(BaseScraper):
    """
    Selenium-based scraper with advanced human behavior simulation.
    
    Features:
    - Undetected Chrome driver for stealth
    - Realistic mouse movements and scrolling
    - JavaScript execution and complex interaction handling
    - Maximum anti-detection capabilities
    """
    
    def __init__(self, config_file: Optional[str] = None, **kwargs):
        """Initialize Selenium scraper"""
        super().__init__(config_file, **kwargs)
        self.driver = None
        self.wait = None
        self.actions = None
        self.setup_driver()
        
    def setup_driver(self):
        """Setup Chrome driver with stealth and human-like settings"""
        try:
            # Use undetected-chromedriver if available
            if UNDETECTED_AVAILABLE and self.config.get('stealth.avoid_detection', True):
                options = uc.ChromeOptions()
                self._configure_chrome_options(options)
                self.driver = uc.Chrome(options=options)
                self.logger.info("Using undetected Chrome driver")
            else:
                options = Options()
                self._configure_chrome_options(options)
                self.driver = webdriver.Chrome(options=options)
                self.logger.info("Using standard Chrome driver")
                
            # Configure driver settings
            self.driver.implicitly_wait(10)
            self.wait = WebDriverWait(self.driver, 30)
            self.actions = ActionChains(self.driver)
            
            # Set window size to common resolution
            self.driver.set_window_size(1366, 768)
            
            # Execute stealth scripts
            self._execute_stealth_scripts()
            
        except Exception as e:
            self.logger.error(f"Failed to setup Chrome driver: {e}")
            raise
            
    def _configure_chrome_options(self, options):
        """Configure Chrome options for stealth and functionality"""
        # Stealth options
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-plugins")
        options.add_argument("--disable-images")  # Faster loading
        
        # User agent
        user_agent = self.config.get_user_agent()
        options.add_argument(f"--user-agent={user_agent}")
        
        # Download preferences
        download_prefs = {
            "download.default_directory": str(self.download_folder.absolute()),
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "safebrowsing.enabled": True,
            "safebrowsing.disable_download_protection": True
        }
        options.add_experimental_option("prefs", download_prefs)
        
        # Exclude automation switches
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
    def _execute_stealth_scripts(self):
        """Execute JavaScript to hide automation traces"""
        stealth_scripts = [
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})",
            "Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})",
            "Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})",
            "window.chrome = { runtime: {} }",
        ]
        
        for script in stealth_scripts:
            try:
                self.driver.execute_script(script)
            except Exception as e:
                self.logger.debug(f"Stealth script failed: {e}")
                
    def scrape_documents(self, url: str) -> ScrapingResult:
        """
        Main scraping method for document download.
        
        Args:
            url: Base URL to scrape documents from
            
        Returns:
            ScrapingResult with session statistics
        """
        self.start_session()
        
        try:
            # Navigate to main page
            self.logger.info(f"Navigating to {url}")
            self._navigate_with_behavior(url)
            
            # Find document categories
            categories = self._discover_categories()
            self.logger.info(f"Found {len(categories)} document categories")
            
            # Process each category
            for category in categories:
                try:
                    self._process_category(category)
                    
                    # Human-like delay between categories
                    delay = self.behavior_sim.get_category_delay()
                    self.logger.info(f"Waiting {delay:.1f}s before next category")
                    time.sleep(delay)
                    
                except Exception as e:
                    self.logger.error(f"Error processing category {category.get('name', 'unknown')}: {e}")
                    continue
                    
        except Exception as e:
            self.logger.error(f"Scraping session failed: {e}")
            self.result.errors.append(f"Session error: {e}")
            
        finally:
            self.end_session()
            
        return self.result
        
    def _navigate_with_behavior(self, url: str):
        """Navigate to URL with human-like behavior"""
        with RateLimitContext(self.rate_limiter, url):
            self.driver.get(url)
            
        # Simulate page load waiting
        load_delay = self.behavior_sim.human_delay(3, 6)
        
        # Simulate reading the page
        try:
            page_text = self.driver.find_element(By.TAG_NAME, "body").text
            reading_time = self.behavior_sim.simulate_reading_time(len(page_text))
            if reading_time > 0:
                self.logger.debug(f"Simulating reading time: {reading_time:.1f}s")
                time.sleep(reading_time)
        except Exception:
            pass
            
        # Simulate scrolling
        self._simulate_scrolling()
        
    def _simulate_scrolling(self):
        """Simulate human-like scrolling behavior"""
        if not self.config.get('behavior.scrolling', True):
            return
            
        try:
            # Get page dimensions
            page_height = self.driver.execute_script("return document.body.scrollHeight")
            viewport_height = self.driver.execute_script("return window.innerHeight")
            
            if page_height <= viewport_height:
                return  # No need to scroll
                
            # Generate scroll pattern
            scroll_positions = self.behavior_sim.generate_scroll_pattern(page_height, viewport_height)
            
            for position in scroll_positions:
                self.driver.execute_script(f"window.scrollTo(0, {position})")
                time.sleep(random.uniform(0.5, 2.0))
                
        except Exception as e:
            self.logger.debug(f"Scrolling simulation failed: {e}")
            
    def _discover_categories(self) -> List[Dict[str, str]]:
        """Discover document categories on the page"""
        categories = []
        
        # Common selectors for document categories
        category_selectors = [
            "a[href*='folder']",
            "a[href*='category']",
            "a[href*='documents']",
            ".folder a",
            ".category a",
            ".document-category a"
        ]
        
        for selector in category_selectors:
            try:
                elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                
                for element in elements:
                    try:
                        name = element.text.strip()
                        href = element.get_attribute('href')
                        
                        if name and href and self._is_valid_category_link(href):
                            categories.append({
                                'name': name,
                                'url': href,
                                'element': element
                            })
                            
                    except Exception as e:
                        self.logger.debug(f"Error processing category element: {e}")
                        continue
                        
                if categories:
                    break  # Found categories with this selector
                    
            except Exception as e:
                self.logger.debug(f"Selector {selector} failed: {e}")
                continue
                
        return categories
        
    def _is_valid_category_link(self, href: str) -> bool:
        """Check if a link is a valid category link"""
        if not href:
            return False
            
        # Skip external links
        base_domain = urlparse(self.config.get('site.base_url', '')).netloc
        link_domain = urlparse(href).netloc
        
        if link_domain and link_domain != base_domain:
            return False
            
        # Skip common non-category links
        skip_patterns = ['javascript:', 'mailto:', '#', 'login', 'search']
        for pattern in skip_patterns:
            if pattern in href.lower():
                return False
                
        return True
        
    def _process_category(self, category: Dict[str, str]):
        """Process a single document category"""
        category_name = category['name']
        category_url = category['url']
        
        self.logger.info(f"Processing category: {category_name}")
        
        # Navigate to category page
        self._navigate_with_behavior(category_url)
        
        # Find documents in category
        documents = self._find_documents_in_category()
        self.logger.info(f"Found {len(documents)} documents in {category_name}")
        
        # Download each document
        for i, document in enumerate(documents):
            try:
                self._download_document(document, category_name)
                
                # Human delay between downloads
                self.behavior_sim.human_delay(2, 5)
                
                # Occasional longer break
                if self.behavior_sim.should_take_break(i + 1, time.time() - self.session_start_time):
                    self.behavior_sim.take_break(30, 120)
                    
            except Exception as e:
                self.logger.error(f"Error downloading document {i+1}: {e}")
                self.record_download_failure(document.get('name', f'doc_{i+1}'), str(e))
                continue
                
    def _find_documents_in_category(self) -> List[Dict[str, str]]:
        """Find downloadable documents in current category"""
        documents = []
        
        # Common selectors for download links
        download_selectors = [
            "a[href*='download']",
            "a[href*='.pdf']",
            "a[href*='.doc']",
            "a[href*='file']",
            ".download-link",
            ".document-link a"
        ]
        
        for selector in download_selectors:
            try:
                elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                
                for element in elements:
                    try:
                        name = element.text.strip() or element.get_attribute('title') or 'document'
                        href = element.get_attribute('href')
                        
                        if href and self._is_valid_document_link(href):
                            documents.append({
                                'name': name,
                                'url': href,
                                'element': element
                            })
                            
                    except Exception as e:
                        self.logger.debug(f"Error processing document element: {e}")
                        continue
                        
                if documents:
                    break  # Found documents with this selector
                    
            except Exception as e:
                self.logger.debug(f"Document selector {selector} failed: {e}")
                continue
                
        return documents
        
    def _is_valid_document_link(self, href: str) -> bool:
        """Check if a link is a valid document download link"""
        if not href:
            return False
            
        # Check for common document file extensions
        doc_extensions = ['.pdf', '.doc', '.docx', '.txt', '.csv', '.xlsx', '.xls']
        if any(ext in href.lower() for ext in doc_extensions):
            return True
            
        # Check for download indicators
        download_indicators = ['download', 'file', 'attachment']
        if any(indicator in href.lower() for indicator in download_indicators):
            return True
            
        return False
        
    def _download_document(self, document: Dict[str, str], category: str):
        """Download a single document"""
        doc_name = document['name']
        doc_url = document['url']
        element = document['element']
        
        # Check if we should download this file
        if not self.should_download_file(doc_name):
            self.logger.debug(f"Skipping {doc_name} based on filters")
            return
            
        self.logger.info(f"Downloading: {doc_name}")
        
        try:
            # Simulate human-like clicking
            self._human_click(element)
            
            # Wait for download to start/complete
            download_wait_time = random.uniform(3, 8)
            time.sleep(download_wait_time)
            
            # Verify download (basic check)
            if self._verify_download(doc_name, category):
                self.record_download_success(doc_name, category)
            else:
                self.record_download_failure(doc_name, "Download verification failed")
                
        except Exception as e:
            self.record_download_failure(doc_name, str(e))
            raise
            
    def _human_click(self, element):
        """Perform human-like click on element"""
        try:
            # Scroll element into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            time.sleep(random.uniform(0.5, 1.5))
            
            # Move mouse to element (if mouse movements enabled)
            if self.config.get('behavior.mouse_movements', True):
                self.actions.move_to_element(element).perform()
                time.sleep(random.uniform(0.2, 0.8))
                
            # Click element
            element.click()
            
        except Exception as e:
            # Fallback to JavaScript click
            self.logger.debug(f"Standard click failed, using JavaScript: {e}")
            self.driver.execute_script("arguments[0].click();", element)
            
    def _verify_download(self, filename: str, category: str) -> bool:
        """Basic verification that download completed"""
        # This is a simple check - in practice, you might want more sophisticated verification
        category_folder = self.get_category_folder(category)
        
        # Look for files that might match (downloads often have different names)
        if category_folder.exists():
            files = list(category_folder.glob("*"))
            # Simple heuristic: if there are new files, assume download worked
            return len(files) > 0
            
        return False
        
    def cleanup(self):
        """Cleanup browser resources"""
        if self.driver:
            try:
                self.driver.quit()
                self.logger.info("Browser closed successfully")
            except Exception as e:
                self.logger.error(f"Error closing browser: {e}")
            finally:
                self.driver = None
