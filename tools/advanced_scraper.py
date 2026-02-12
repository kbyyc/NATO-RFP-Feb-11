#!/usr/bin/env python3
"""
Advanced RFP Document Scraper
Wrapper for the shared scraping_utilities package.
"""

import sys
import os
import argparse
import json
import logging
from pathlib import Path

# Add project root to path to ensure scraping_utilities can be imported
current_dir = Path(__file__).resolve().parent
project_root = current_dir.parent
sys.path.append(str(project_root))

from scraping_utilities.selenium_scraper import SeleniumScraper
from scraping_utilities.playwright_scraper import PlaywrightScraper
from scraping_utilities.requests_scraper import RequestsScraper

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("advanced_scraper")

def load_config(config_path):
    """Load configuration from JSON file"""
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except Exception as e:
        logger.error(f"Failed to load config from {config_path}: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description="Advanced Document Scraper")
    parser.add_argument("--url", help="Target URL to scrape")
    parser.add_argument("--config", default="rfp_config.json", help="Path to configuration file")
    parser.add_argument("--mode", choices=["selenium", "playwright", "requests"], default="selenium",
                        help="Scraping mode (default: selenium)")
    parser.add_argument("--download-dir", help="Directory to save downloads")
    parser.add_argument("--headless", action="store_true", help="Run in headless mode")

    args = parser.parse_args()

    # Load config defaults
    config = load_config(args.config)

    # Override with CLI args
    scraper_config = {}
    if config:
        # Extract relevant sections from rfp_config.json structure if present
        if 'target' in config:
            target = config['target']
            scraper_config['site'] = {
                'base_url': target.get('base_url'),
                'name': target.get('name', 'rfp_documents')
            }
            if 'scraping' in target:
                scraper_config['behavior'] = target['scraping'].get('behavior', {})

    # Initialize appropriate scraper
    try:
        if args.mode == "selenium":
            logger.info("Initializing Selenium Scraper...")
            scraper = SeleniumScraper(config_file=None) # Start with defaults
            # Inject overrides would go here if base_scraper supported dict injection better
            # For now relying on defaults or a dedicated yaml if we generate one
        elif args.mode == "playwright":
            logger.info("Initializing Playwright Scraper...")
            scraper = PlaywrightScraper(config_file=None)
        else:
            logger.info("Initializing Requests Scraper...")
            scraper = RequestsScraper(config_file=None)

        # Determine target URL
        target_url = args.url
        if not target_url and config and 'target' in config:
            target_url = config['target'].get('start_url')
            if not target_url and 'base_url' in config['target']:
                 target_url = config['target']['base_url']

        if not target_url:
            logger.error("No target URL specified via --url or config file")
            sys.exit(1)

        logger.info(f"Starting scrape of {target_url}")

        # Override download folder if provided
        if args.download_dir:
            scraper.download_folder = Path(args.download_dir)
            scraper.download_folder.mkdir(parents=True, exist_ok=True)

        # Execute
        result = scraper.scrape_documents(target_url)

        # Report
        print(f"\n✅ Scraping Completed")
        print(f"Total Files: {result.total_files}")
        print(f"Successful: {result.successful_downloads}")
        print(f"Failed: {result.failed_downloads}")
        print(f"Download Location: {result.download_folder}")

        # Save results manifest
        manifest = {
            "timestamp": str(result.session_duration), # leveraging existing field for now
            "stats": {
                "total": result.total_files,
                "success": result.successful_downloads,
                "failed": result.failed_downloads
            },
            "downloads_dir": str(result.download_folder)
        }

        manifest_path = Path(str(result.download_folder)) / "scraping_manifest.json"
        with open(manifest_path, 'w') as f:
            json.dump(manifest, f, indent=2)

    except Exception as e:
        logger.error(f"Scraper execution failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
