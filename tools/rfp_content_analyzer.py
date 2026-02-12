#!/usr/bin/env python3
"""
RFP Content Analyzer (Refactored)
Extracts text from PDFs and analyzes for configured keywords.
"""

import json
from pathlib import Path
import logging
from typing import Dict, List, Optional
import re
import sys

# Try multiple PDF libraries for best results
try:
    import pdfplumber
    PDFPLUMBER_AVAILABLE = True
except ImportError:
    PDFPLUMBER_AVAILABLE = False

try:
    import fitz  # PyMuPDF
    PYMUPDF_AVAILABLE = True
except ImportError:
    PYMUPDF_AVAILABLE = False

try:
    from pypdf import PdfReader
    PYPDF_AVAILABLE = True
except ImportError:
    PYPDF_AVAILABLE = False

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class RFPContentAnalyzer:
    def __init__(self, config_path: str = "rfp_config.json", output_dir: str = "extraction"):
        self.config = self._load_config(config_path)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

        self.results = {
            'successful': [],
            'failed': [],
            'total_pages': 0,
            'total_chars': 0
        }

        # Choose best available library
        if PDFPLUMBER_AVAILABLE:
            self.primary_method = 'pdfplumber'
            logger.info("✅ Using pdfplumber (best quality)")
        elif PYMUPDF_AVAILABLE:
            self.primary_method = 'pymupdf'
            logger.info("✅ Using PyMuPDF")
        elif PYPDF_AVAILABLE:
            self.primary_method = 'pypdf'
            logger.info("✅ Using pypdf")
        else:
            logger.error("❌ No PDF extraction library available")
            self.primary_method = None

    def _load_config(self, path: str) -> Dict:
        try:
            with open(path, 'r') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Failed to load config: {e}")
            return {}

    def extract_with_pdfplumber(self, pdf_path: Path) -> Dict:
        try:
            text_content = []
            page_count = 0
            with pdfplumber.open(pdf_path) as pdf:
                page_count = len(pdf.pages)
                for i, page in enumerate(pdf.pages, 1):
                    page_text = page.extract_text()
                    if page_text:
                        text_content.append(f"\\n--- Page {i} ---\\n")
                        text_content.append(page_text)
            full_text = '\\n'.join(text_content)
            return {'success': True, 'text': full_text, 'pages': page_count, 'chars': len(full_text), 'method': 'pdfplumber'}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def extract_with_pymupdf(self, pdf_path: Path) -> Dict:
        try:
            text_content = []
            doc = fitz.open(pdf_path)
            page_count = len(doc)
            for i, page in enumerate(doc, 1):
                page_text = page.get_text()
                if page_text:
                    text_content.append(f"\\n--- Page {i} ---\\n")
                    text_content.append(page_text)
            doc.close()
            full_text = '\\n'.join(text_content)
            return {'success': True, 'text': full_text, 'pages': page_count, 'chars': len(full_text), 'method': 'pymupdf'}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def extract_with_pypdf(self, pdf_path: Path) -> Dict:
        try:
            text_content = []
            reader = PdfReader(pdf_path)
            page_count = len(reader.pages)
            for i, page in enumerate(reader.pages, 1):
                page_text = page.extract_text()
                if page_text:
                    text_content.append(f"\\n--- Page {i} ---\\n")
                    text_content.append(page_text)
            full_text = '\\n'.join(text_content)
            return {'success': True, 'text': full_text, 'pages': page_count, 'chars': len(full_text), 'method': 'pypdf'}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def extract_text(self, pdf_path: Path) -> Dict:
        logger.info(f"📄 Extracting: {pdf_path.name}")
        if not pdf_path.exists():
            return {'success': False, 'error': 'File not found'}

        if self.primary_method == 'pdfplumber': result = self.extract_with_pdfplumber(pdf_path)
        elif self.primary_method == 'pymupdf': result = self.extract_with_pymupdf(pdf_path)
        elif self.primary_method == 'pypdf': result = self.extract_with_pypdf(pdf_path)
        else: return {'success': False, 'error': 'No extraction library available'}

        if not result.get('success'):
            if PYMUPDF_AVAILABLE and self.primary_method != 'pymupdf': result = self.extract_with_pymupdf(pdf_path)
            if not result.get('success') and PYPDF_AVAILABLE and self.primary_method != 'pypdf': result = self.extract_with_pypdf(pdf_path)

        return result

    def search_keywords(self, text: str, keywords: List[str]) -> Dict:
        text_lower = text.lower()
        found_keywords = {}
        for keyword in keywords:
            pattern = re.compile(r'\\b' + re.escape(keyword.lower()) + r'\\b')
            matches = pattern.findall(text_lower)
            if matches:
                found_keywords[keyword] = len(matches)
        return found_keywords

    def save_extracted_text(self, pdf_path: Path, text: str, metadata: Dict) -> Path:
        output_filename = pdf_path.stem + '.md'
        output_path = self.output_dir / output_filename
        markdown_content = f"# {metadata.get('title', pdf_path.stem)}\\n\\n**Source**: {pdf_path.name}\\n**Unordered Metadata**: {metadata}\\n\\n---\\n\\n{text}\\n"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        return output_path

    def process_directory(self, pdf_dir: Path) -> Dict:
        pdf_files = list(pdf_dir.glob('*.pdf'))
        logger.info(f"📂 Found {len(pdf_files)} PDF files in {pdf_dir}")

        analysis_config = self.config.get('analysis', {})
        keywords = analysis_config.get('high_priority_keywords', []) + analysis_config.get('medium_priority_keywords', [])

        for i, pdf_file in enumerate(pdf_files, 1):
            result = self.extract_text(pdf_file)
            if not result.get('success'):
                self.results['failed'].append({'file': str(pdf_file), 'error': result.get('error')})
                continue

            text = result['text']
            stats = {'pages': result['pages'], 'chars': result['chars'], 'method': result['method']}
            self.results['total_pages'] += stats['pages']
            self.results['total_chars'] += stats['chars']

            keyword_matches = self.search_keywords(text, keywords) if keywords else {}

            self.save_extracted_text(pdf_file, text, {'title': pdf_file.stem, **stats})

            self.results['successful'].append({
                'file': str(pdf_file),
                'keywords_found': keyword_matches,
                **stats
            })

            if keyword_matches:
                logger.info(f"  🔍 Keywords: {keyword_matches}")

        return self.results

def main():
    try:
        analyzer = RFPContentAnalyzer()
        # Default download dir from downloader script (usually 'downloads')
        # We might want to make this configurable too
        pdf_dir = Path("downloads")
        if not pdf_dir.exists():
            print("❌ 'downloads' directory not found.")
            return

        results = analyzer.process_directory(pdf_dir)

        with open('extraction_results.json', 'w') as f:
            json.dump(results, f, indent=2)

        print(f"✅ Analysis complete: {len(results['successful'])} successful, {len(results['failed'])} failed.")

    except Exception as e:
        logger.error(f"Execution failed: {e}")

if __name__ == "__main__":
    main()
