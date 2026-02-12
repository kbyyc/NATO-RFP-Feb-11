#!/usr/bin/env python3
"""
RFP Document Scraper
Generic scraper for CivicWeb and similar municipal portals.
Configuration driven via rfp_config.json.
"""

import requests
import time
import re
from bs4 import BeautifulSoup
from pathlib import Path
from typing import List, Dict, Tuple
import json
from urllib.parse import urljoin, urlparse
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class RFPDocumentScraper:
    def __init__(self, config_path: str = "rfp_config.json"):
        self.config = self._load_config(config_path)
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        self.base_url = self.config['target']['base_url']
        self.delay_between_requests = 3
        self.found_documents = []

    def _load_config(self, path: str) -> Dict:
        try:
            with open(path, 'r') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Failed to load config: {e}")
            raise

    def get_page(self, url: str, retries: int = 3) -> requests.Response:
        """Get a page with retries and respectful delay"""
        for attempt in range(retries):
            try:
                time.sleep(self.delay_between_requests)
                response = self.session.get(url, timeout=30)
                response.raise_for_status()
                logger.info(f"Successfully fetched: {url}")
                return response
            except requests.RequestException as e:
                logger.warning(f"Attempt {attempt + 1} failed for {url}: {e}")
                if attempt == retries - 1:
                    raise
                time.sleep(5 * (attempt + 1))

    def extract_document_links(self, html_content: str, base_url: str) -> List[Dict]:
        """Extract document links from HTML content using configured selectors"""
        soup = BeautifulSoup(html_content, 'html.parser')
        documents = []

        selectors = self.config['target']['scraping'].get('selectors', ['a[href*=".pdf"]'])

        for selector in selectors:
            links = soup.select(selector)
            for link in links:
                href = link.get('href')
                if href:
                    full_url = urljoin(base_url, href)
                    title = link.get_text(strip=True) or link.get('title', '')

                    # Basic date extraction attempt
                    date_match = re.search(r'(\d{4}[-/]\d{1,2}[-/]\d{1,2})', title + ' ' + href)
                    date = date_match.group(1) if date_match else None

                    documents.append({
                        'url': full_url,
                        'title': title,
                        'date': date,
                        'type': self._get_document_type(href, title)
                    })

        return documents

    def _get_document_type(self, href: str, title: str) -> str:
        """Determine document type from URL or title"""
        text = (href + ' ' + title).lower()
        if any(k in text for k in ['minute', 'meeting']): return 'minutes'
        if any(k in text for k in ['agenda']): return 'agenda'
        if any(k in text for k in ['resolution']): return 'resolution'
        if any(k in text for k in ['bylaw']): return 'bylaw'
        if any(k in text for k in ['policy']): return 'policy'
        if any(k in text for k in ['budget']): return 'budget'
        return 'document'

    def analyze_document_relevance(self, doc: Dict) -> int:
        """Score document relevance based on configured keywords"""
        score = 0
        title_lower = doc['title'].lower()

        analysis_config = self.config.get('analysis', {})
        high_priority = analysis_config.get('high_priority_keywords', [])
        medium_priority = analysis_config.get('medium_priority_keywords', [])

        score += sum(3 for k in high_priority if k.lower() in title_lower)
        score += sum(2 for k in medium_priority if k.lower() in title_lower)

        return min(score, 10)

    def discover_documents(self) -> List[Dict]:
        """Discover documents from the portal"""
        start_path = self.config['target']['scraping']['start_url']
        start_url = urljoin(self.base_url, start_path)
        logger.info(f"Starting discovery at {start_url}")

        try:
            response = self.get_page(start_url)
            documents = self.extract_document_links(response.text, self.base_url)

            # Simple 1-level depth for folders if standard CivicWeb structure
            soup = BeautifulSoup(response.text, 'html.parser')
            # This selector might need to be configurable too for non-CivicWeb sites
            folder_links = soup.select('a[href*="/filepro/documents/"]')

            for folder_link in folder_links[:5]: # conservative limit
                folder_href = folder_link.get('href')
                if folder_href and folder_href != start_path:
                    folder_url = urljoin(self.base_url, folder_href)
                    try:
                        folder_res = self.get_page(folder_url)
                        folder_docs = self.extract_document_links(folder_res.text, self.base_url)
                        documents.extend(folder_docs)
                    except Exception as e:
                        logger.warning(f"Failed folder {folder_url}: {e}")

        except Exception as e:
            logger.error(f"Discovery failed: {e}")
            return []

        # Dedup
        seen = set()
        unique = []
        for doc in documents:
            if doc['url'] not in seen:
                seen.add(doc['url'])
                unique.append(doc)

        return unique

    def save_findings(self, documents: List[Dict], filename: str = "rfp_documents_found.json"):
        """Save found documents to JSON"""
        # Score them first
        for doc in documents:
            doc['relevance_score'] = self.analyze_document_relevance(doc)

        # Sort
        documents.sort(key=lambda x: x['relevance_score'], reverse=True)

        with open(filename, 'w') as f:
            json.dump(documents, f, indent=2)
        logger.info(f"Saved {len(documents)} documents to {filename}")

def main():
    try:
        scraper = RFPDocumentScraper()
        docs = scraper.discover_documents()
        scraper.save_findings(docs)
        print(f"✅ Found {len(docs)} documents.")
    except Exception as e:
        logger.error(f"Execution failed: {e}")

if __name__ == "__main__":
    main()
