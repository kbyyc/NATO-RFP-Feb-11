#!/usr/bin/env python3
"""
RFP Package Generator
Creates DOCX proposal packages based on configuration.
"""

import subprocess
from pathlib import Path
import shutil
import sys
import json
import logging

logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

class ProposalGenerator:
    def __init__(self, config_path: str = "rfp_config.json"):
        self.config = self._load_config(config_path)
        self.package_name = self.config.get('packaging', {}).get('output_name', 'Proposal_Package')
        self.output_dir = Path(self.package_name)
        # Assuming we run this from the workspace root
        self.source_dir = Path(".claude")

    def _load_config(self, path: str) -> dict:
        try:
            with open(path, 'r') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Failed to load config: {e}")
            sys.exit(1)

    def convert_md_to_docx(self, md_path: Path, output_filename: str) -> bool:
        if not md_path.exists():
            logger.warning(f"⚠️  Source file not found: {md_path}")
            return False

        output_file = self.output_dir / f"{output_filename}.docx"

        try:
            subprocess.run([
                'pandoc',
                str(md_path),
                '-o', str(output_file),
                '--toc',
                '--toc-depth=3',
                '-V', 'geometry:margin=1in',
                '-f', 'markdown+hard_line_breaks'
            ], check=True, capture_output=True, text=True)

            logger.info(f"✅ Created: {output_file.name}")
            return True
        except subprocess.CalledProcessError as e:
            logger.error(f"❌ Conversion failed for {output_filename}: {e.stderr}")
            return False
        except FileNotFoundError:
            logger.error("❌ Pandoc not found. Please install (brew install pandoc).")
            return False

    def generate(self):
        logger.info(f"📦 Generating: {self.package_name}")

        self.output_dir.mkdir(exist_ok=True)

        docs = self.config.get('packaging', {}).get('documents', [])
        success_count = 0

        for doc in docs:
            src_str = doc.get('src')
            dest_name = doc.get('dest')

            if not src_str or not dest_name:
                logger.warning("Skipping invalid document entry in config")
                continue

            src_path = Path(src_str)

            # Try to find the file if it doesn't exist at the exact path
            if not src_path.exists():
                 # Check in .claude/templates or similar common spots
                 potential_paths = [
                     Path(".claude/templates") / src_path.name,
                     Path(".claude/rfp-content") / src_path.name,
                     Path(".claude") / src_path
                 ]
                 for p in potential_paths:
                     if p.exists():
                         src_path = p
                         break

            if self.convert_md_to_docx(src_path, dest_name):
                success_count += 1

        logger.info(f"🎉 Generated {success_count}/{len(docs)} documents in {self.output_dir}")

def main():
    generator = ProposalGenerator()
    generator.generate()

if __name__ == "__main__":
    main()
