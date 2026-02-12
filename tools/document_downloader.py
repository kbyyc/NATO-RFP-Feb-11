#!/usr/bin/env python3
"""
Document downloader for City of Camrose documents using discovered URLs.
Downloads documents from camrose_documents_found.json for detailed analysis.
"""

import json
import requests
import time
import os
from pathlib import Path
from urllib.parse import urlparse
import logging
from typing import Dict, List, Optional

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class CamroseDocumentDownloader:
    def __init__(self, download_dir: str = "downloads"):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        self.download_dir = Path(download_dir)
        self.download_dir.mkdir(exist_ok=True)

        # Conservative rate limiting for municipal site
        self.delay_between_downloads = 5
        self.max_file_size = 50 * 1024 * 1024  # 50MB limit

        self.downloaded_files = []
        self.failed_downloads = []

    def sanitize_filename(self, title: str, url: str) -> str:
        """Create a safe filename from document title"""
        # Extract document ID from URL for uniqueness
        doc_id = url.split('/')[-1] if '/' in url else 'unknown'

        # Clean title for filename
        import re
        safe_title = re.sub(r'[^\w\s-]', '', title).strip()
        safe_title = re.sub(r'[-\s]+', '-', safe_title)
        safe_title = safe_title[:50]  # Limit length

        return f"{doc_id}_{safe_title}"

    def get_file_extension(self, response: requests.Response, url: str) -> str:
        """Determine file extension from response headers or URL"""
        content_type = response.headers.get('content-type', '').lower()

        if 'pdf' in content_type:
            return '.pdf'
        elif 'msword' in content_type:
            return '.doc'
        elif 'wordprocessingml' in content_type:
            return '.docx'
        elif 'text/html' in content_type:
            return '.html'
        elif 'text/plain' in content_type:
            return '.txt'
        else:
            # Try to get from URL
            if url.endswith('.pdf'):
                return '.pdf'
            elif url.endswith('.doc'):
                return '.doc'
            elif url.endswith('.docx'):
                return '.docx'
            else:
                return '.pdf'  # Default assumption for municipal documents

    def download_document(self, doc: Dict) -> Optional[str]:
        """Download a single document"""
        url = doc['url']
        title = doc['title']
        doc_type = doc['type']
        relevance = doc.get('relevance_score', 0)

        logger.info(f"Downloading: {title} (Score: {relevance})")
        logger.info(f"  URL: {url}")

        try:
            # Respectful delay
            time.sleep(self.delay_between_downloads)

            # Download with stream to check size
            response = self.session.get(url, stream=True, timeout=30)
            response.raise_for_status()

            # Check content length
            content_length = response.headers.get('content-length')
            if content_length and int(content_length) > self.max_file_size:
                logger.warning(f"  Skipping large file: {content_length} bytes")
                return None

            # Generate filename
            base_filename = self.sanitize_filename(title, url)
            extension = self.get_file_extension(response, url)
            filename = f"{base_filename}{extension}"

            # Create category subdirectory
            category_dir = self.download_dir / doc_type
            category_dir.mkdir(exist_ok=True)

            file_path = category_dir / filename

            # Skip if already exists
            if file_path.exists():
                logger.info(f"  Already exists: {file_path}")
                return str(file_path)

            # Download content
            total_size = 0
            with open(file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        total_size += len(chunk)

                        # Check size during download
                        if total_size > self.max_file_size:
                            logger.warning(f"  File too large during download: {total_size} bytes")
                            f.close()
                            file_path.unlink()  # Delete partial file
                            return None

            logger.info(f"  Downloaded: {file_path} ({total_size:,} bytes)")
            return str(file_path)

        except requests.RequestException as e:
            logger.error(f"  Download failed: {e}")
            return None
        except Exception as e:
            logger.error(f"  Unexpected error: {e}")
            return None

    def load_document_list(self, json_file: str) -> List[Dict]:
        """Load document list from JSON file"""
        try:
            with open(json_file, 'r') as f:
                documents = json.load(f)
            logger.info(f"Loaded {len(documents)} documents from {json_file}")
            return documents
        except Exception as e:
            logger.error(f"Failed to load document list: {e}")
            return []

    def filter_documents_by_relevance(self, documents: List[Dict], min_score: int = 3) -> List[Dict]:
        """Filter documents by relevance score"""
        filtered = [doc for doc in documents if doc.get('relevance_score', 0) >= min_score]
        logger.info(f"Filtered to {len(filtered)} documents with score >= {min_score}")
        return filtered

    def download_priority_documents(self, documents: List[Dict]) -> Dict:
        """Download documents prioritized by relevance"""
        # Sort by relevance score (highest first)
        sorted_docs = sorted(documents, key=lambda x: x.get('relevance_score', 0), reverse=True)

        results = {
            'downloaded': [],
            'failed': [],
            'skipped': []
        }

        logger.info(f"Starting download of {len(sorted_docs)} documents...")

        for i, doc in enumerate(sorted_docs, 1):
            logger.info(f"\n--- Document {i}/{len(sorted_docs)} ---")

            file_path = self.download_document(doc)

            if file_path:
                results['downloaded'].append({
                    'doc': doc,
                    'file_path': file_path
                })
            else:
                results['failed'].append(doc)

        return results

    def create_download_summary(self, results: Dict, output_file: str = "download_summary.json"):
        """Create summary of download results"""
        summary = {
            'download_date': time.strftime('%Y-%m-%d %H:%M:%S'),
            'total_attempted': len(results['downloaded']) + len(results['failed']),
            'successful_downloads': len(results['downloaded']),
            'failed_downloads': len(results['failed']),
            'download_rate': len(results['downloaded']) / (len(results['downloaded']) + len(results['failed'])) * 100 if (len(results['downloaded']) + len(results['failed'])) > 0 else 0,
            'downloaded_files': results['downloaded'],
            'failed_downloads': results['failed']
        }

        with open(output_file, 'w') as f:
            json.dump(summary, f, indent=2)

        logger.info(f"Download summary saved to {output_file}")
        return summary

def main():
    """Main execution function"""
    logger.info("Starting City of Camrose document downloading")

    # Initialize downloader
    downloader = CamroseDocumentDownloader()

    # Load document list
    documents = downloader.load_document_list('camrose_documents_found.json')
    if not documents:
        logger.error("No documents to download")
        return

    # Filter to relevant documents (score >= 3)
    relevant_docs = downloader.filter_documents_by_relevance(documents, min_score=3)

    if not relevant_docs:
        logger.warning("No relevant documents found. Trying all documents...")
        relevant_docs = documents[:10]  # Download top 10 regardless of score

    # Download documents
    results = downloader.download_priority_documents(relevant_docs)

    # Create summary
    summary = downloader.create_download_summary(results)

    # Print results
    print("\n" + "="*60)
    print("DOCUMENT DOWNLOAD SUMMARY")
    print("="*60)
    print(f"Total attempted: {summary['total_attempted']}")
    print(f"Successful downloads: {summary['successful_downloads']}")
    print(f"Failed downloads: {summary['failed_downloads']}")
    print(f"Success rate: {summary['download_rate']:.1f}%")

    if summary['successful_downloads'] > 0:
        print(f"\nDownloaded files saved to: {downloader.download_dir}")
        print("\nSuccessfully downloaded documents:")
        print("-" * 40)

        for item in results['downloaded'][:10]:  # Show first 10
            doc = item['doc']
            file_path = item['file_path']
            print(f"[{doc['relevance_score']}] {doc['title'][:50]}...")
            print(f"    File: {file_path}")
            print()

    if summary['failed_downloads'] > 0:
        print(f"\nFailed downloads: {summary['failed_downloads']}")
        for doc in results['failed'][:5]:  # Show first 5 failures
            print(f"  - {doc['title'][:50]}...")

    print(f"\nNext steps:")
    print(f"1. Review downloaded files in: {downloader.download_dir}")
    print(f"2. Extract text content from PDFs for analysis")
    print(f"3. Search for SCADA, infrastructure, and budget keywords")

if __name__ == "__main__":
    main()