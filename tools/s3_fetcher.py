#!/usr/bin/env python3
"""
S3 Document Fetcher
Downloads documents and uploads them directly to AWS S3.
"""

import json
import requests
import time
import os
from pathlib import Path
import logging
from typing import Dict, List, Optional
import boto3
from botocore.exceptions import ClientError, NoCredentialsError
import tempfile
import argparse

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("s3_fetcher")

class S3DocumentFetcher:
    def __init__(self,
                 s3_bucket: Optional[str] = None,
                 s3_prefix: str = "rfp-documents",
                 use_temp_dir: bool = True):

        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })

        # Cloud storage setup
        self.s3_bucket = s3_bucket or os.getenv('S3_BUCKET')
        self.s3_prefix = s3_prefix
        self.use_temp_dir = use_temp_dir

        # Initialize S3 client if credentials available
        self.s3_client = None
        self.cloud_enabled = False
        self._init_s3_client()

        # Rate limiting
        self.delay_between_downloads = 2
        self.max_file_size = 50 * 1024 * 1024  # 50MB

        # Results tracking
        self.results = {
            'cloud_uploads': [],
            'local_files': [],
            'failed': []
        }

    def _init_s3_client(self):
        """Initialize S3 client if credentials are available"""
        try:
            self.s3_client = boto3.client('s3')
            # Test credentials with a simple operation
            self.s3_client.list_buckets()
            self.cloud_enabled = True
            logger.info("✅ S3 client initialized successfully")

            if self.s3_bucket:
                logger.info(f"📁 Using S3 bucket: {self.s3_bucket}")
            else:
                logger.warning("⚠️ No S3_BUCKET specified")

        except (NoCredentialsError, ClientError) as e:
            logger.warning(f"⚠️ S3 not available: {e}")
            self.cloud_enabled = False

    def create_bucket_if_needed(self):
        """Create S3 bucket if it doesn't exist"""
        if not self.cloud_enabled or not self.s3_bucket:
            return False

        try:
            self.s3_client.head_bucket(Bucket=self.s3_bucket)
            logger.info(f"✅ Bucket {self.s3_bucket} exists")
            return True
        except ClientError as e:
            error_code = int(e.response['Error']['Code'])
            if error_code == 404:
                try:
                    self.s3_client.create_bucket(Bucket=self.s3_bucket)
                    logger.info(f"✅ Created bucket {self.s3_bucket}")
                    return True
                except ClientError as create_error:
                    logger.error(f"❌ Failed to create bucket: {create_error}")
                    return False
            else:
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

    def upload_to_s3(self, file_content: bytes, s3_key: str, metadata: Dict) -> bool:
        """Upload file content directly to S3"""
        if not self.cloud_enabled:
            return False

        try:
            self.s3_client.put_object(
                Bucket=self.s3_bucket,
                Key=s3_key,
                Body=file_content,
                Metadata={
                    'original-title': metadata.get('title', ''),
                    'document-type': metadata.get('type', ''),
                    'relevance-score': str(metadata.get('relevance_score', 0)),
                    'source-url': metadata.get('url', ''),
                    'download-date': time.strftime('%Y-%m-%d-%H-%M-%S')
                },
                ContentType=metadata.get('content_type', 'application/pdf')
            )

            # Generate presigned URL for easy access
            try:
                url = self.s3_client.generate_presigned_url(
                    'get_object',
                    Params={'Bucket': self.s3_bucket, 'Key': s3_key},
                    ExpiresIn=86400  # 24 hours
                )
            except Exception:
                url = f"s3://{self.s3_bucket}/{s3_key}"

            logger.info(f"☁️ Uploaded to S3: s3://{self.s3_bucket}/{s3_key}")
            return url

        except ClientError as e:
            logger.error(f"❌ S3 upload failed: {e}")
            return False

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
        """Fetch a document and store in cloud/local"""
        url = doc['url']
        title = doc.get('title', 'Untitled')
        doc_type = doc.get('type', 'document')
        relevance = doc.get('relevance_score', 0)

        logger.info(f"📥 Fetching: {title}")

        result = {
            'doc': doc,
            'success': False,
            'cloud_url': None,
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

            # Try cloud upload first
            if self.cloud_enabled and self.s3_bucket:
                s3_key = f"{self.s3_prefix}/{doc_type}/{filename}"
                cloud_url = self.upload_to_s3(file_content, s3_key, metadata)
                if cloud_url:
                    result['cloud_url'] = cloud_url
                    result['success'] = True
                    self.results['cloud_uploads'].append(result)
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
    parser = argparse.ArgumentParser(description="S3 Document Fetcher")
    parser.add_argument("--json", help="JSON file containing document list", required=True)
    parser.add_argument("--bucket", help="S3 bucket name")
    parser.add_argument("--prefix", default="rfp-documents", help="S3 prefix")

    args = parser.parse_args()

    print("☁️ S3 Document Fetcher")
    print("=" * 60)

    # Initialize fetcher
    fetcher = S3DocumentFetcher(
        s3_bucket=args.bucket,
        s3_prefix=args.prefix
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
    print("📊 S3 FETCH SUMMARY")
    print("=" * 60)
    print(f"☁️ Cloud uploads: {len(results['cloud_uploads'])}")
    print(f"💾 Local files: {len(results['local_files'])}")
    print(f"❌ Failed: {len(results['failed'])}")

    if results['cloud_uploads']:
        print(f"\n☁️ S3 files:")
        for item in results['cloud_uploads'][:5]:
            print(f"  • {item['doc'].get('title', 'Untitled')}")
            print(f"    🔗 {item['cloud_url']}")

    # Save detailed results
    with open('s3_fetch_results.json', 'w') as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    main()
