#!/usr/bin/env python3
"""
PDF Text Extractor
Extracts text content from downloaded PDFs for analysis.
"""

import json
from pathlib import Path
import logging
from typing import Dict, List, Optional
import re
import argparse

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
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("pdf_extractor")

class PDFTextExtractor:
    def __init__(self, output_dir: str = "extracted_text"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True) # Ensure parents exist

        # Track extraction results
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

    def extract_with_pdfplumber(self, pdf_path: Path) -> Dict:
        """Extract text using pdfplumber (best quality)"""
        try:
            text_content = []
            page_count = 0

            with pdfplumber.open(pdf_path) as pdf:
                page_count = len(pdf.pages)

                for i, page in enumerate(pdf.pages, 1):
                    page_text = page.extract_text()
                    if page_text:
                        text_content.append(f"\n--- Page {i} ---\n")
                        text_content.append(page_text)

            full_text = '\n'.join(text_content)

            return {
                'success': True,
                'text': full_text,
                'pages': page_count,
                'chars': len(full_text),
                'method': 'pdfplumber'
            }

        except Exception as e:
            logger.error(f"pdfplumber extraction failed: {e}")
            return {'success': False, 'error': str(e)}

    def extract_with_pymupdf(self, pdf_path: Path) -> Dict:
        """Extract text using PyMuPDF"""
        try:
            text_content = []

            doc = fitz.open(pdf_path)
            page_count = len(doc)

            for i, page in enumerate(doc, 1):
                page_text = page.get_text()
                if page_text:
                    text_content.append(f"\n--- Page {i} ---\n")
                    text_content.append(page_text)

            doc.close()
            full_text = '\n'.join(text_content)

            return {
                'success': True,
                'text': full_text,
                'pages': page_count,
                'chars': len(full_text),
                'method': 'pymupdf'
            }

        except Exception as e:
            logger.error(f"PyMuPDF extraction failed: {e}")
            return {'success': False, 'error': str(e)}

    def extract_with_pypdf(self, pdf_path: Path) -> Dict:
        """Extract text using pypdf"""
        try:
            text_content = []

            reader = PdfReader(pdf_path)
            page_count = len(reader.pages)

            for i, page in enumerate(reader.pages, 1):
                page_text = page.extract_text()
                if page_text:
                    text_content.append(f"\n--- Page {i} ---\n")
                    text_content.append(page_text)

            full_text = '\n'.join(text_content)

            return {
                'success': True,
                'text': full_text,
                'pages': page_count,
                'chars': len(full_text),
                'method': 'pypdf'
            }

        except Exception as e:
            logger.error(f"pypdf extraction failed: {e}")
            return {'success': False, 'error': str(e)}

    def extract_text(self, pdf_path: Path) -> Dict:
        """Extract text from PDF using best available method"""
        logger.info(f"📄 Extracting text from: {pdf_path.name}")

        if not pdf_path.exists():
            logger.error(f"❌ File not found: {pdf_path}")
            return {'success': False, 'error': 'File not found'}

        # Try primary method
        if self.primary_method == 'pdfplumber':
            result = self.extract_with_pdfplumber(pdf_path)
        elif self.primary_method == 'pymupdf':
            result = self.extract_with_pymupdf(pdf_path)
        elif self.primary_method == 'pypdf':
            result = self.extract_with_pypdf(pdf_path)
        else:
            return {'success': False, 'error': 'No extraction library available'}

        # Try fallback methods if primary fails
        if not result.get('success'):
            logger.warning(f"⚠️ Primary method failed, trying fallbacks...")

            if PYMUPDF_AVAILABLE and self.primary_method != 'pymupdf':
                result = self.extract_with_pymupdf(pdf_path)

            if not result.get('success') and PYPDF_AVAILABLE and self.primary_method != 'pypdf':
                result = self.extract_with_pypdf(pdf_path)

        return result

    def search_keywords(self, text: str, keywords: List[str]) -> Dict:
        """Search for keywords in extracted text"""
        text_lower = text.lower()
        found_keywords = {}

        for keyword in keywords:
            pattern = re.compile(r'\b' + re.escape(keyword.lower()) + r'\b')
            matches = pattern.findall(text_lower)
            if matches:
                found_keywords[keyword] = len(matches)

        return found_keywords

    def extract_relevant_sections(self, text: str, keywords: List[str], context_chars: int = 200) -> List[Dict]:
        """Extract text sections containing keywords with context"""
        sections = []
        text_lower = text.lower()

        for keyword in keywords:
            pattern = re.compile(r'\b' + re.escape(keyword.lower()) + r'\b')

            for match in pattern.finditer(text_lower):
                start = max(0, match.start() - context_chars)
                end = min(len(text), match.end() + context_chars)

                context = text[start:end]

                sections.append({
                    'keyword': keyword,
                    'position': match.start(),
                    'context': context.strip()
                })

        return sections

    def save_extracted_text(self, pdf_path: Path, text: str, metadata: Dict) -> Path:
        """Save extracted text to markdown file"""
        # Create output filename
        output_filename = pdf_path.stem + '.md'
        output_path = self.output_dir / output_filename

        # Create markdown document
        markdown_content = f"""# {metadata.get('title', pdf_path.stem)}

**Source**: {pdf_path.name}
**Extraction Method**: {metadata.get('method', 'unknown')}
**Pages**: {metadata.get('pages', 0)}
**Characters**: {metadata.get('chars', 0):,}

---

{text}
"""

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)

        logger.info(f"💾 Saved text to: {output_path}")
        return output_path

    def process_pdf(self, pdf_path: Path, keywords: Optional[List[str]] = None) -> Dict:
        """Process a single PDF: extract text, search keywords, save output"""
        result = self.extract_text(pdf_path)

        if not result.get('success'):
            logger.error(f"❌ Failed to extract: {pdf_path.name}")
            self.results['failed'].append({
                'file': str(pdf_path),
                'error': result.get('error')
            })
            return result

        # Get extracted text
        text = result['text']
        pages = result['pages']
        chars = result['chars']
        method = result['method']

        # Update stats
        self.results['total_pages'] += pages
        self.results['total_chars'] += chars

        # Search for keywords
        keyword_matches = {}
        relevant_sections = []

        if keywords:
            keyword_matches = self.search_keywords(text, keywords)
            if keyword_matches:
                relevant_sections = self.extract_relevant_sections(text, keywords)

        # Save extracted text
        output_path = self.save_extracted_text(pdf_path, text, {
            'title': pdf_path.stem,
            'method': method,
            'pages': pages,
            'chars': chars
        })

        # Record success
        extraction_result = {
            'file': str(pdf_path),
            'output': str(output_path),
            'pages': pages,
            'chars': chars,
            'method': method,
            'keywords_found': keyword_matches,
            'relevant_sections': len(relevant_sections)
        }

        self.results['successful'].append(extraction_result)

        logger.info(f"✅ Extracted: {pages} pages, {chars:,} characters")
        if keyword_matches:
            logger.info(f"🔍 Keywords found: {keyword_matches}")

        return extraction_result

    def process_directory(self, pdf_dir: Path, keywords: Optional[List[str]] = None) -> Dict:
        """Process all PDFs in a directory"""
        pdf_files = list(pdf_dir.glob('*.pdf'))

        logger.info(f"📂 Found {len(pdf_files)} PDF files in {pdf_dir}")

        for i, pdf_file in enumerate(pdf_files, 1):
            logger.info(f"\n--- Processing {i}/{len(pdf_files)} ---")
            self.process_pdf(pdf_file, keywords)

        return self.results

def main():
    parser = argparse.ArgumentParser(description="PDF Text Extractor")
    parser.add_argument("--dir", help="Directory containing PDFs", required=True)
    parser.add_argument("--output", help="Output directory", default="extracted_text")
    parser.add_argument("--keywords", help="Comma-separated keywords to search", default="")

    args = parser.parse_args()

    print("📄 PDF Text Extractor")
    print("=" * 60)

    # Initialize extractor
    extractor = PDFTextExtractor(output_dir=args.output)

    # Keywords
    keywords = [k.strip() for k in args.keywords.split(',')] if args.keywords else []

    # Process downloaded PDFs
    pdf_dir = Path(args.dir)

    if not pdf_dir.exists():
        logger.error(f"❌ PDF directory not found: {pdf_dir}")
        return

    if keywords:
        logger.info(f"🔍 Searching for: {', '.join(keywords)}...")

    # Process all PDFs
    results = extractor.process_directory(pdf_dir, keywords=keywords)

    # Print summary
    print("\n" + "=" * 60)
    print("📊 EXTRACTION SUMMARY")
    print("=" * 60)
    print(f"✅ Successful: {len(results['successful'])}")
    print(f"❌ Failed: {len(results['failed'])}")
    print(f"📄 Total pages: {results['total_pages']:,}")
    print(f"📝 Total characters: {results['total_chars']:,}")

    # Show documents with keywords
    matching_docs = [doc for doc in results['successful'] if doc['keywords_found']]

    if matching_docs:
        print(f"\n🎯 Documents with keywords: {len(matching_docs)}")
        print("-" * 60)

        for doc in matching_docs[:10]:  # Show top 10
            filename = Path(doc['file']).name[:50]
            keywords = doc['keywords_found']
            total_mentions = sum(keywords.values())
            print(f"📋 {filename}")
            print(f"   Keywords: {total_mentions} total mentions")
            for keyword, count in sorted(keywords.items(), key=lambda x: x[1], reverse=True)[:5]:
                print(f"     • {keyword}: {count}x")
            print()

    # Save comprehensive results
    with open('extraction_results.json', 'w') as f:
        json.dump(results, f, indent=2)

    print(f"\n📄 Detailed results saved to: extraction_results.json")
    print(f"📁 Extracted text files saved to: {extractor.output_dir}/")

if __name__ == "__main__":
    main()
