#!/usr/bin/env python3
"""
Google Cloud Storage Document Fetcher
Downloads documents and uploads them directly to GCS.
"""

import json
import requests
import time
import os
from pathlib import Path
import logging
from typing import Dict, List, Optional
import tempfile
import argparse

# Google Cloud Storage imports
try:
    from google.cloud import storage
    from google.cloud.exceptions import NotFound, Forbidden
    from google.auth.exceptions import DefaultCredentialsError
    GCS_AVAILABLE = True
except ImportError:
    GCS_AVAILABLE = False
    storage = None

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("gcs_fetcher")

class GCSDocumentFetcher:
    def __init__(self,
                 gcs_bucket: Optional[str] = None,
                 gcs_prefix: str = "rfp-documents",
                 project_id: Optional[str] = None,
                 use_temp_dir: bool = True):

        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })

        # GCS configuration
        self.gcs_bucket_name = gcs_bucket or os.getenv('GCS_BUCKET')
        self.gcs_prefix = gcs_prefix
        self.project_id = project_id or os.getenv('GOOGLE_CLOUD_PROJECT')
        self.use_temp_dir = use_temp_dir

        # Initialize GCS client
        self.gcs_client = None
        self.gcs_bucket = None
        self.cloud_enabled = False
        self._init_gcs_client()

        # Rate limiting
        self.delay_between_downloads = 2
        self.max_file_size = 50 * 1024 * 1024  # 50MB

        # Results tracking
        self.results = {
            'gcs_uploads': [],
            'local_files': [],
            'failed': []
        }

    def _init_gcs_client(self):
        """Initialize Google Cloud Storage client"""
        if not GCS_AVAILABLE:
            logger.error("❌ Google Cloud Storage library not available")
            return

        try:
            # Initialize client (will use default credentials)
            self.gcs_client = storage.Client(project=self.project_id)

            # Test credentials with a simple operation
            list(self.gcs_client.list_buckets(max_results=1))

            self.cloud_enabled = True
            logger.info("✅ Google Cloud Storage client initialized successfully")

            if self.project_id:
                logger.info(f"🏗️ Using project: {self.project_id}")
            else:
                logger.info("🏗️ Using default project from credentials")

            if self.gcs_bucket_name:
                logger.info(f"🪣 Target bucket: {self.gcs_bucket_name}")
            else:
                logger.warning("⚠️ No GCS_BUCKET specified")

        except DefaultCredentialsError as e:
            logger.error(f"❌ Google Cloud credentials not found: {e}")
            self.cloud_enabled = False
        except Exception as e:
            logger.error(f"❌ GCS initialization failed: {e}")
            self.cloud_enabled = False

    def create_bucket_if_needed(self):
        """Create GCS bucket if it doesn't exist"""
        if not self.cloud_enabled or not self.gcs_bucket_name:
            return False

        try:
            # Try to get existing bucket
            self.gcs_bucket = self.gcs_client.bucket(self.gcs_bucket_name)
            self.gcs_bucket.reload()  # This will raise NotFound if bucket doesn't exist
            logger.info(f"✅ Bucket {self.gcs_bucket_name} exists")
            return True

        except NotFound:
            try:
                # Create new bucket
                self.gcs_bucket = self.gcs_client.create_bucket(
                    self.gcs_bucket_name,
                    location="US"  # or specify your preferred location
                )
                logger.info(f"✅ Created bucket {self.gcs_bucket_name}")
                return True
            except Exception as create_error:
                logger.error(f"❌ Failed to create bucket: {create_error}")
                return False

        except Exception as e:
            logger.error(f"❌ Bucket access error: {e}")
            return False

    def sanitize_filename(self, title: str, url: str) -> str:
        """Create a safe filename from document title"""
        import re
        doc_id = url.split('/')[-1] if '/' in url else 'unknown'
        safe_title = re.sub(r'[^\w\s-]', '', title).strip()
        safe_title = re.sub(r'[-\s]+', '-', safe_title)
        safe_title = safe_title[:50]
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
        elif url.endswith('.pdf'):
            return '.pdf'
        else:
            return '.pdf'

    def upload_to_gcs(self, file_content: bytes, gcs_path: str, metadata: Dict) -> Optional[str]:
        """Upload file content directly to Google Cloud Storage"""
        if not self.cloud_enabled or not self.gcs_bucket:
            return None

        try:
            # Create blob object
            blob = self.gcs_bucket.blob(gcs_path)

            # Set metadata
            blob.metadata = {
                'original-title': metadata.get('title', ''),
                'document-type': metadata.get('type', ''),
                'relevance-score': str(metadata.get('relevance_score', 0)),
                'source-url': metadata.get('url', ''),
                'download-date': time.strftime('%Y-%m-%d-%H-%M-%S'),
                'scraped-by': 'rfp-toolkit'
            }

            # Upload content with correct content type
            content_type = metadata.get('content_type', 'application/pdf')
            blob.upload_from_string(
                file_content,
                content_type=content_type
            )

            # Make blob publicly readable (can be restricted based on bucket policy)
            # blob.make_public()
            # public_url = blob.public_url

            # Using Authenticated URL instead for security by default
            gcs_uri = f"gs://{self.gcs_bucket_name}/{gcs_path}"

            logger.info(f"☁️ Uploaded to GCS: {gcs_uri}")
            return gcs_uri

        except Exception as e:
            logger.error(f"❌ GCS upload failed: {e}")
            return None

    def save_to_local_temp(self, file_content: bytes, filename: str) -> Optional[str]:
        """Save file to local temporary directory"""
        try:
            if self.use_temp_dir:
                temp_dir = Path(tempfile.gettempdir()) / "rfp_documents"
                temp_dir.mkdir(exist_ok=True)
                file_path = temp_dir / filename
            else:
                downloads_dir = Path("downloads")
                downloads_dir.mkdir(exist_ok=True)
                file_path = downloads_dir / filename

            with open(file_path, 'wb') as f:
                f.write(file_content)

            logger.info(f"💾 Saved locally: {file_path}")
            return str(file_path)

        except Exception as e:
            logger.error(f"❌ Local save failed: {e}")
            return None

    def fetch_document(self, doc: Dict) -> Dict:
        """Fetch a document and store in GCS/local"""
        url = doc['url']
        title = doc.get('title', 'Untitled')
        doc_type = doc.get('type', 'document')
        relevance = doc.get('relevance_score', 0)

        logger.info(f"📥 Fetching: {title}")

        result = {
            'doc': doc,
            'success': False,
            'gcs_url': None,
            'local_path': None,
            'file_size': 0,
            'error': None
        }

        try:
            # Respectful delay
            time.sleep(self.delay_between_downloads)

            # Download content into memory
            response = self.session.get(url, stream=True, timeout=30)
            response.raise_for_status()

            # Read content in chunks
            file_content = b''
            total_size = 0

            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file_content += chunk
                    total_size += len(chunk)

                    if total_size > self.max_file_size:
                        raise ValueError(f"File too large: {total_size} bytes")

            # Generate filename
            base_filename = self.sanitize_filename(title, url)
            extension = self.get_file_extension(response, url)
            filename = f"{base_filename}{extension}"

            # Prepare metadata
            metadata = {
                'title': title,
                'type': doc_type,
                'relevance_score': relevance,
                'url': url,
                'content_type': response.headers.get('content-type', 'application/pdf')
            }

            result['file_size'] = total_size

            # Try GCS upload first
            if self.cloud_enabled and self.gcs_bucket:
                gcs_path = f"{self.gcs_prefix}/{doc_type}/{filename}"
                gcs_url = self.upload_to_gcs(file_content, gcs_path, metadata)
                if gcs_url:
                    result['gcs_url'] = gcs_url
                    result['success'] = True
                    self.results['gcs_uploads'].append(result)
                    return result

            # Fallback to local storage
            local_path = self.save_to_local_temp(file_content, filename)
            if local_path:
                result['local_path'] = local_path
                result['success'] = True
                self.results['local_files'].append(result)
            else:
                result['error'] = "Failed to save locally"
                self.results['failed'].append(result)

        except Exception as e:
            logger.error(f"❌ Fetch failed: {e}")
            result['error'] = str(e)
            self.results['failed'].append(result)

        return result

    def fetch_documents_from_list(self, documents: List[Dict]) -> Dict:
        """Fetch multiple documents"""
        if self.cloud_enabled:
            self.create_bucket_if_needed()

        for i, doc in enumerate(documents, 1):
            logger.info(f"\n--- Document {i}/{len(documents)} ---")
            self.fetch_document(doc)

        return self.results

def main():
    parser = argparse.ArgumentParser(description="GCS Document Fetcher")
    parser.add_argument("--json", help="JSON file containing document list", required=True)
    parser.add_argument("--bucket", help="GCS bucket name")
    parser.add_argument("--project", help="GCP Project ID")
    parser.add_argument("--prefix", default="rfp_docs", help="GCS prefix (folder)")

    args = parser.parse_args()

    print("☁️ GCS Document Fetcher")
    print("=" * 60)

    # Initialize fetcher
    fetcher = GCSDocumentFetcher(
        gcs_bucket=args.bucket,
        project_id=args.project,
        gcs_prefix=args.prefix
    )

    # Load document list
    try:
        with open(args.json, 'r') as f:
            documents = json.load(f)
        logger.info(f"📋 Loaded {len(documents)} documents")
    except Exception as e:
        logger.error(f"❌ Failed to load documents: {e}")
        return

    # Fetch documents
    results = fetcher.fetch_documents_from_list(documents)

    # Summary
    print("\n" + "=" * 60)
    print("📊 GOOGLE CLOUD FETCH SUMMARY")
    print("=" * 60)
    print(f"☁️ GCS uploads: {len(results['gcs_uploads'])}")
    print(f"💾 Local files: {len(results['local_files'])}")
    print(f"❌ Failed: {len(results['failed'])}")

    if results['gcs_uploads']:
        print(f"\n☁️ GCS files:")
        for item in results['gcs_uploads'][:5]:
            print(f"  • {item['doc'].get('title', 'Untitled')}")
            print(f"    🔗 {item['gcs_url']}")

    # Save detailed results
    with open('gcs_fetch_results.json', 'w') as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    main()
