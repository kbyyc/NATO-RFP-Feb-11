"""
Playwright-based scraper with modern browser automation and stealth capabilities.
"""

import asyncio
import time
import random
from pathlib import Path
from typing import List, Dict, Optional, Any
from urllib.parse import urljoin, urlparse

try:
    from playwright.async_api import async_playwright, Browser, BrowserContext, Page
    PLAYWRIGHT_AVAILABLE = True
except ImportError:
    PLAYWRIGHT_AVAILABLE = False

from .base_scraper import BaseScraper, ScrapingResult
from .rate_limiter import RateLimitContext


class PlaywrightScraper(BaseScraper):
    """
    Playwright-based scraper with modern browser automation.
    
    Features:
    - Modern browser automation with better performance than Selenium
    - Built-in download handling and network interception
    - Stealth capabilities and fingerprint randomization
    - Async/await support for better resource utilization
    """
    
    def __init__(self, config_file: Optional[str] = None, **kwargs):
        """Initialize Playwright scraper"""
        if not PLAYWRIGHT_AVAILABLE:
            raise ImportError("Playwright not available. Install with: pip install playwright")
            
        super().__init__(config_file, **kwargs)
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        
    async def setup_browser(self):
        """Setup Playwright browser with stealth settings"""
        try:
            self.playwright = await async_playwright().start()
            
            # Launch browser with stealth options
            self.browser = await self.playwright.chromium.launch(
                headless=self.config.get('browser.headless', False),
                args=[
                    '--disable-blink-features=AutomationControlled',
                    '--disable-dev-shm-usage',
                    '--no-sandbox',
                    '--disable-gpu'
                ]
            )
            
            # Create context with stealth settings
            self.context = await self.browser.new_context(
                user_agent=self.config.get_user_agent(),
                viewport={'width': 1366, 'height': 768},
                accept_downloads=True,
                ignore_https_errors=True
            )
            
            # Add stealth scripts
            await self._add_stealth_scripts()
            
            # Create page
            self.page = await self.context.new_page()
            
            # Set download path
            await self.page.set_extra_http_headers({
                'Accept-Language': 'en-US,en;q=0.9'
            })
            
            self.logger.info("Playwright browser setup completed")
            
        except Exception as e:
            self.logger.error(f"Failed to setup Playwright browser: {e}")
            raise
            
    async def _add_stealth_scripts(self):
        """Add stealth scripts to hide automation"""
        stealth_script = """
        // Remove webdriver property
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined,
        });
        
        // Mock plugins
        Object.defineProperty(navigator, 'plugins', {
            get: () => [1, 2, 3, 4, 5],
        });
        
        // Mock languages
        Object.defineProperty(navigator, 'languages', {
            get: () => ['en-US', 'en'],
        });
        
        // Add chrome object
        window.chrome = {
            runtime: {},
        };
        
        // Mock permissions
        const originalQuery = window.navigator.permissions.query;
        window.navigator.permissions.query = (parameters) => (
            parameters.name === 'notifications' ?
                Promise.resolve({ state: Notification.permission }) :
                originalQuery(parameters)
        );
        """
        
        await self.context.add_init_script(stealth_script)
        
    def scrape_documents(self, url: str) -> ScrapingResult:
        """
        Main scraping method (sync wrapper for async implementation).
        
        Args:
            url: Base URL to scrape documents from
            
        Returns:
            ScrapingResult with session statistics
        """
        return asyncio.run(self._scrape_documents_async(url))
        
    async def _scrape_documents_async(self, url: str) -> ScrapingResult:
        """Async implementation of document scraping"""
        self.start_session()
        
        try:
            # Setup browser
            await self.setup_browser()
            
            # Navigate to main page
            self.logger.info(f"Navigating to {url}")
            await self._navigate_with_behavior(url)
            
            # Find document categories
            categories = await self._discover_categories()
            self.logger.info(f"Found {len(categories)} document categories")
            
            # Process each category
            for category in categories:
                try:
                    await self._process_category(category)
                    
                    # Human-like delay between categories
                    delay = self.behavior_sim.get_category_delay()
                    self.logger.info(f"Waiting {delay:.1f}s before next category")
                    await asyncio.sleep(delay)
                    
                except Exception as e:
                    self.logger.error(f"Error processing category {category.get('name', 'unknown')}: {e}")
                    continue
                    
        except Exception as e:
            self.logger.error(f"Scraping session failed: {e}")
            self.result.errors.append(f"Session error: {e}")
            
        finally:
            await self.cleanup_async()
            self.end_session()
            
        return self.result
        
    async def _navigate_with_behavior(self, url: str):
        """Navigate to URL with human-like behavior"""
        with RateLimitContext(self.rate_limiter, url):
            await self.page.goto(url, wait_until='domcontentloaded')
            
        # Simulate page load waiting
        load_delay = self.behavior_sim.human_delay(3, 6)
        
        # Simulate reading the page
        try:
            page_text = await self.page.text_content('body')
            if page_text:
                reading_time = self.behavior_sim.simulate_reading_time(len(page_text))
                if reading_time > 0:
                    self.logger.debug(f"Simulating reading time: {reading_time:.1f}s")
                    await asyncio.sleep(reading_time)
        except Exception:
            pass
            
        # Simulate scrolling
        await self._simulate_scrolling()
        
    async def _simulate_scrolling(self):
        """Simulate human-like scrolling behavior"""
        if not self.config.get('behavior.scrolling', True):
            return
            
        try:
            # Get page dimensions
            dimensions = await self.page.evaluate("""
                () => ({
                    pageHeight: document.body.scrollHeight,
                    viewportHeight: window.innerHeight
                })
            """)
            
            page_height = dimensions['pageHeight']
            viewport_height = dimensions['viewportHeight']
            
            if page_height <= viewport_height:
                return  # No need to scroll
                
            # Generate scroll pattern
            scroll_positions = self.behavior_sim.generate_scroll_pattern(page_height, viewport_height)
            
            for position in scroll_positions:
                await self.page.evaluate(f"window.scrollTo(0, {position})")
                await asyncio.sleep(random.uniform(0.5, 2.0))
                
        except Exception as e:
            self.logger.debug(f"Scrolling simulation failed: {e}")
            
    async def _discover_categories(self) -> List[Dict[str, str]]:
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
                elements = await self.page.query_selector_all(selector)
                
                for element in elements:
                    try:
                        name = await element.text_content()
                        href = await element.get_attribute('href')
                        
                        if name and href and self._is_valid_category_link(href):
                            # Convert relative URLs to absolute
                            if not href.startswith('http'):
                                href = urljoin(self.page.url, href)
                                
                            categories.append({
                                'name': name.strip(),
                                'url': href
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
        
    async def _process_category(self, category: Dict[str, str]):
        """Process a single document category"""
        category_name = category['name']
        category_url = category['url']
        
        self.logger.info(f"Processing category: {category_name}")
        
        # Navigate to category page
        await self._navigate_with_behavior(category_url)
        
        # Find documents in category
        documents = await self._find_documents_in_category()
        self.logger.info(f"Found {len(documents)} documents in {category_name}")
        
        # Download each document
        for i, document in enumerate(documents):
            try:
                await self._download_document(document, category_name)
                
                # Human delay between downloads
                delay = random.uniform(2, 5)
                await asyncio.sleep(delay)
                
                # Occasional longer break
                if self.behavior_sim.should_take_break(i + 1, time.time() - self.session_start_time):
                    break_time = random.uniform(30, 120)
                    self.logger.info(f"Taking break for {break_time:.1f}s")
                    await asyncio.sleep(break_time)
                    
            except Exception as e:
                self.logger.error(f"Error downloading document {i+1}: {e}")
                self.record_download_failure(document.get('name', f'doc_{i+1}'), str(e))
                continue
                
    async def _find_documents_in_category(self) -> List[Dict[str, str]]:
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
                elements = await self.page.query_selector_all(selector)
                
                for element in elements:
                    try:
                        name = await element.text_content()
                        href = await element.get_attribute('href')
                        title = await element.get_attribute('title')
                        
                        display_name = name or title or 'document'
                        
                        if href and self._is_valid_document_link(href):
                            # Convert relative URLs to absolute
                            if not href.startswith('http'):
                                href = urljoin(self.page.url, href)
                                
                            documents.append({
                                'name': display_name.strip(),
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
        
    async def _download_document(self, document: Dict[str, str], category: str):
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
            # Setup download handling
            category_folder = self.get_category_folder(category)
            category_folder.mkdir(exist_ok=True)
            
            # Handle download with Playwright's built-in download handling
            async with self.page.expect_download() as download_info:
                await self._human_click(element)
                
            download = await download_info.value
            
            # Save download to appropriate folder
            filename = self.sanitize_filename(doc_name)
            if not filename.endswith(('.pdf', '.doc', '.docx', '.txt', '.csv', '.xlsx')):
                # Try to get extension from suggested filename
                suggested = download.suggested_filename
                if suggested and '.' in suggested:
                    ext = '.' + suggested.split('.')[-1]
                    filename += ext
                    
            filepath = category_folder / filename
            await download.save_as(filepath)
            
            self.record_download_success(doc_name, category)
            
        except Exception as e:
            self.record_download_failure(doc_name, str(e))
            raise
            
    async def _human_click(self, element):
        """Perform human-like click on element"""
        try:
            # Scroll element into view
            await element.scroll_into_view_if_needed()
            await asyncio.sleep(random.uniform(0.5, 1.5))
            
            # Move mouse to element (if mouse movements enabled)
            if self.config.get('behavior.mouse_movements', True):
                await element.hover()
                await asyncio.sleep(random.uniform(0.2, 0.8))
                
            # Click element
            await element.click()
            
        except Exception as e:
            self.logger.debug(f"Human click failed: {e}")
            # Fallback to force click
            await element.click(force=True)
            
    async def cleanup_async(self):
        """Cleanup browser resources (async)"""
        try:
            if self.page:
                await self.page.close()
            if self.context:
                await self.context.close()
            if self.browser:
                await self.browser.close()
            if self.playwright:
                await self.playwright.stop()
                
            self.logger.info("Playwright browser closed successfully")
            
        except Exception as e:
            self.logger.error(f"Error closing Playwright browser: {e}")
        finally:
            self.page = None
            self.context = None
            self.browser = None
            self.playwright = None
            
    def cleanup(self):
        """Cleanup browser resources (sync wrapper)"""
        if self.browser:
            asyncio.run(self.cleanup_async())
