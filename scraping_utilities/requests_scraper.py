"""
Requests-based scraper with lightweight HTTP session management.
"""

import os
import time
import random
from pathlib import Path
from typing import List, Dict, Optional, Any, Union
from urllib.parse import urljoin, urlparse, urlunparse
import mimetypes

import requests
from bs4 import BeautifulSoup

from .base_scraper import BaseScraper, ScrapingResult
from .rate_limiter import RateLimitContext


class RequestsScraper(BaseScraper):
    """
    Requests-based scraper with session management and BeautifulSoup parsing.
    
    Features:
    - Lightweight HTTP-based scraping
    - Session persistence and cookie management
    - Fastest option for simple document downloads
    - Good for sites without heavy JavaScript requirements
    """
    
    def __init__(self, config_file: Optional[str] = None, **kwargs):
        """Initialize Requests scraper"""
        super().__init__(config_file, **kwargs)
        self.session = requests.Session()
        self.setup_session()
        
    def setup_session(self):
        """Configure session with human-like headers and settings"""
        # Set human-like headers
        self.session.headers.update({
            'User-Agent': self.config.get_user_agent(),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Cache-Control': 'max-age=0'
        })
        
        # Configure session settings
        self.session.max_redirects = 10
        
        # Set timeouts
        self.default_timeout = (10, 30)  # (connect, read)
        
        self.logger.info("Requests session configured")
        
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
            # Get main page
            self.logger.info(f"Fetching main page: {url}")
            soup = self._get_page_content(url)
            if not soup:
                raise Exception("Failed to load main page")
                
            # Simulate reading time
            self._simulate_page_interaction(soup)
            
            # Find document categories
            categories = self._discover_categories(soup, url)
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
        
    def _get_page_content(self, url: str, retries: int = 3) -> Optional[BeautifulSoup]:
        """
        Get page content with error handling and retries.
        
        Args:
            url: URL to fetch
            retries: Number of retry attempts
            
        Returns:
            BeautifulSoup object or None if failed
        """
        for attempt in range(retries):
            try:
                with RateLimitContext(self.rate_limiter, url):
                    response = self.session.get(
                        url, 
                        timeout=self.default_timeout,
                        allow_redirects=True
                    )
                    response.raise_for_status()
                    
                # Parse with BeautifulSoup
                soup = BeautifulSoup(response.content, 'html.parser')
                return soup
                
            except requests.exceptions.RequestException as e:
                self.logger.warning(f"Request failed (attempt {attempt + 1}/{retries}): {e}")
                if attempt < retries - 1:
                    delay = self.behavior_sim.get_error_recovery_delay(attempt + 1)
                    time.sleep(delay)
                else:
                    self.logger.error(f"All attempts failed for {url}")
                    return None
                    
        return None
        
    def _simulate_page_interaction(self, soup: BeautifulSoup):
        """Simulate human interaction with page content"""
        if not self.config.get('behavior.simulate_reading', True):
            return
            
        # Get page text for reading simulation
        page_text = soup.get_text()
        reading_time = self.behavior_sim.simulate_reading_time(len(page_text))
        
        if reading_time > 0:
            self.logger.debug(f"Simulating reading time: {reading_time:.1f}s")
            time.sleep(reading_time)
            
        # Simulate random distraction
        self.behavior_sim.simulate_distraction()
        
    def _discover_categories(self, soup: BeautifulSoup, base_url: str) -> List[Dict[str, str]]:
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
                elements = soup.select(selector)
                
                for element in elements:
                    try:
                        name = element.get_text(strip=True)
                        href = element.get('href')
                        
                        if name and href and self._is_valid_category_link(href):
                            # Convert relative URLs to absolute
                            if not href.startswith('http'):
                                href = urljoin(base_url, href)
                                
                            categories.append({
                                'name': name,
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
        
    def _process_category(self, category: Dict[str, str]):
        """Process a single document category"""
        category_name = category['name']
        category_url = category['url']
        
        self.logger.info(f"Processing category: {category_name}")
        
        # Get category page
        soup = self._get_page_content(category_url)
        if not soup:
            self.logger.error(f"Failed to load category page: {category_url}")
            return
            
        # Simulate page interaction
        self._simulate_page_interaction(soup)
        
        # Find documents in category
        documents = self._find_documents_in_category(soup, category_url)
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
                
    def _find_documents_in_category(self, soup: BeautifulSoup, base_url: str) -> List[Dict[str, str]]:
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
                elements = soup.select(selector)
                
                for element in elements:
                    try:
                        name = element.get_text(strip=True) or element.get('title', 'document')
                        href = element.get('href')
                        
                        if href and self._is_valid_document_link(href):
                            # Convert relative URLs to absolute
                            if not href.startswith('http'):
                                href = urljoin(base_url, href)
                                
                            documents.append({
                                'name': name,
                                'url': href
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
        
        # Check if we should download this file
        if not self.should_download_file(doc_name):
            self.logger.debug(f"Skipping {doc_name} based on filters")
            return
            
        self.logger.info(f"Downloading: {doc_name}")
        
        try:
            # Get file with streaming
            with RateLimitContext(self.rate_limiter, doc_url):
                response = self.session.get(
                    doc_url,
                    timeout=self.default_timeout,
                    stream=True,
                    allow_redirects=True
                )
                response.raise_for_status()
                
            # Determine filename and extension
            filename = self._determine_filename(doc_name, response, doc_url)
            
            # Create category folder
            category_folder = self.get_category_folder(category)
            category_folder.mkdir(exist_ok=True)
            
            # Download file
            filepath = category_folder / filename
            self._save_file_stream(response, filepath)
            
            self.record_download_success(doc_name, category)
            
        except Exception as e:
            self.record_download_failure(doc_name, str(e))
            raise
            
    def _determine_filename(self, doc_name: str, response: requests.Response, url: str) -> str:
        """Determine appropriate filename for download"""
        filename = self.sanitize_filename(doc_name)
        
        # Try to get filename from Content-Disposition header
        content_disposition = response.headers.get('Content-Disposition', '')
        if 'filename=' in content_disposition:
            try:
                header_filename = content_disposition.split('filename=')[1].strip('"\'')
                if header_filename:
                    filename = self.sanitize_filename(header_filename)
            except Exception:
                pass
                
        # Try to get extension from Content-Type
        content_type = response.headers.get('Content-Type', '')
        if content_type and '.' not in filename:
            extension = mimetypes.guess_extension(content_type.split(';')[0])
            if extension:
                filename += extension
                
        # Try to get extension from URL
        if '.' not in filename:
            url_path = urlparse(url).path
            if '.' in url_path:
                url_ext = '.' + url_path.split('.')[-1]
                if len(url_ext) <= 5:  # Reasonable extension length
                    filename += url_ext
                    
        # Default extension if none found
        if '.' not in filename:
            filename += '.pdf'  # Most common document type
            
        return filename
        
    def _save_file_stream(self, response: requests.Response, filepath: Path):
        """Save file from streaming response"""
        total_size = 0
        chunk_size = 8192
        
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=chunk_size):
                if chunk:  # Filter out keep-alive chunks
                    f.write(chunk)
                    total_size += len(chunk)
                    
                    # Check file size limits
                    max_size = self.config.get('download.max_file_size')
                    if max_size:
                        max_bytes = self._parse_size_string(max_size)
                        if total_size > max_bytes:
                            raise Exception(f"File size {total_size} exceeds limit {max_size}")
                            
        self.logger.debug(f"Downloaded {total_size} bytes to {filepath}")
        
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
        
    def update_headers(self, headers: Dict[str, str]):
        """Update session headers"""
        self.session.headers.update(headers)
        
    def set_cookies(self, cookies: Dict[str, str]):
        """Set session cookies"""
        self.session.cookies.update(cookies)
        
    def get_session_info(self) -> Dict[str, Any]:
        """Get current session information"""
        return {
            'cookies': dict(self.session.cookies),
            'headers': dict(self.session.headers),
            'user_agent': self.session.headers.get('User-Agent')
        }
        
    def cleanup(self):
        """Cleanup session resources"""
        if self.session:
            try:
                self.session.close()
                self.logger.info("Requests session closed successfully")
            except Exception as e:
                self.logger.error(f"Error closing session: {e}")
            finally:
                self.session = None
