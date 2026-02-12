#!/usr/bin/env python3
"""
Simple Document Downloader
Downloads documents from a list of URLs in a JSON file.
"""

import json
import requests
import time
import os
from pathlib import Path
import logging
from typing import Dict, List, Optional
import argparse

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("simple_downloader")

class DocumentDownloader:
    def __init__(self, download_dir: str = "downloads"):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        self.download_dir = Path(download_dir)
        self.download_dir.mkdir(exist_ok=True, parents=True)

        # Conservative rate limiting
        self.delay_between_downloads = 3
        self.max_file_size = 50 * 1024 * 1024  # 50MB limit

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
            if url.endswith('.pdf'): return '.pdf'
            elif url.endswith('.doc'): return '.doc'
            elif url.endswith('.docx'): return '.docx'
            else: return '.pdf'

    def download_document(self, doc: Dict) -> Optional[str]:
        """Download a single document"""
        url = doc['url']
        title = doc.get('title', 'document')
        doc_type = doc.get('type', 'files')

        logger.info(f"Downloading: {title}")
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
            category_dir.mkdir(exist_ok=True, parents=True)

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

    def download_documents(self, documents: List[Dict]) -> Dict:
        """Download list of documents"""
        results = {
            'downloaded': [],
            'failed': []
        }

        logger.info(f"Starting download of {len(documents)} documents...")

        for i, doc in enumerate(documents, 1):
            logger.info(f"\n--- Document {i}/{len(documents)} ---")

            file_path = self.download_document(doc)

            if file_path:
                results['downloaded'].append({
                    'doc': doc,
                    'file_path': file_path
                })
            else:
                results['failed'].append(doc)

        return results

def main():
    parser = argparse.ArgumentParser(description="Simple Document Downloader")
    parser.add_argument("--json", help="JSON file containing document list", required=True)
    parser.add_argument("--output", help="Output directory", default="downloads")

    args = parser.parse_args()

    print("⬇️ Simple Document Downloader")
    print("=" * 60)

    # Initialize downloader
    downloader = DocumentDownloader(download_dir=args.output)

    # Load document list
    try:
        with open(args.json, 'r') as f:
            documents = json.load(f)
        logger.info(f"📋 Loaded {len(documents)} documents")
    except Exception as e:
        logger.error(f"❌ Failed to load documents: {e}")
        return

    # Download documents
    results = downloader.download_documents(documents)

    # Print summary
    print("\n" + "="*60)
    print("DOWNLOAD SUMMARY")
    print("="*60)
    print(f"Successful downloads: {len(results['downloaded'])}")
    print(f"Failed downloads: {len(results['failed'])}")

    if results['downloaded']:
        print(f"\nDownloaded files saved to: {downloader.download_dir}")

    if results['failed']:
        print(f"\nFailed downloads: {len(results['failed'])}")

    # Save detailed results
    with open('download_results.json', 'w') as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    main()
