#!/usr/bin/env python3
"""
RFP Document Discovery Tool
Auto-discovers RFP documents, extracts metadata, tracks amendments.

Usage:
    python3 discover-rfp-docs.py --docs-dir /path/to/rfp/docs --output rfp-metadata.yaml
"""
import argparse
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import yaml
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Import existing PDF extraction infrastructure
try:
    from pdf_extractor import PDFTextExtractor
    PDF_EXTRACTION_AVAILABLE = True
except ImportError:
    logger.warning("PDF extraction not available - metadata extraction will be limited")
    PDF_EXTRACTION_AVAILABLE = False


class RFPDocumentDiscovery:
    """Main discovery orchestrator for RFP documents"""

    # Document type classification patterns
    DOC_TYPE_PATTERNS = {
        "cover_letter": [r"cover\s*letter", r"transmittal"],
        "sow": [r"statement.*work", r"sow\b", r"scope.*work"],
        "bidding_instructions": [r"bidding.*instruction", r"bid.*instruction", r"solicitation.*instruction"],
        "qa": [r"question.*answer", r"q\s*&\s*a", r"q\s*a\b", r"clarification"],
        "contract": [r"contract.*provision", r"terms.*condition", r"general.*provision"],
        "evaluation": [r"evaluation.*criteria", r"scoring", r"rating"],
        "admin": [r"administrative.*form", r"annex.*a", r"certification"],
        "requirements": [r"requirement", r"specification", r"technical.*requirement"],
    }

    # Deadline extraction patterns (in priority order)
    DEADLINE_PATTERNS = [
        # Format: "12:00 hours Central European Time (CET) on Thursday, 26 February 2026"
        (r'(\d{1,2}):(\d{2})\s*hours?\s*[\w\s]*\(([A-Z]{2,4})\)\s*on\s*\w+,?\s*(\d{1,2})\s+(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{4})', 0.98),
        # Format: "26 February 2026 at 12:00 hours CET"
        (r'(\d{1,2})\s+(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{4})\s+at\s+(\d{1,2}):(\d{2})\s*hours?\s*([A-Z]{2,4})?', 0.95),
        # Format: "Thursday, 26 February 2026"
        (r'\w+,?\s*(\d{1,2})\s+(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{4})', 0.90),
        # Format: "2026-02-26 12:00"
        (r'(\d{4})-(\d{2})-(\d{2})\s+(\d{2}):(\d{2})', 0.85),
        # Format: "due by 2/26/2026"
        (r'due.*?(\d{1,2}/\d{1,2}/\d{4})', 0.80),
        # Format: "February 26, 2026"
        (r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2}),?\s+(\d{4})', 0.75),
    ]

    def __init__(self, docs_dir: Path):
        self.docs_dir = Path(docs_dir)
        if not self.docs_dir.exists():
            raise ValueError(f"Directory does not exist: {docs_dir}")

        self.documents = []
        self.metadata = {}

    def discover_documents(self) -> List[Dict]:
        """Scan directory for RFP documents using filename patterns"""
        logger.info(f"Scanning {self.docs_dir} for RFP documents...")

        # RFP filename patterns to detect
        rfp_indicators = [
            r"rfp[- ]?\w+",          # RFP-CO-424296
            r"solicitation",
            r"request.*proposal",
            r"statement.*work|sow",
            r"bidding.*instruction"
        ]

        pdf_count = 0
        for pdf_file in self.docs_dir.glob("**/*.pdf"):
            pdf_count += 1
            doc_info = self.parse_filename(pdf_file)

            # Check if filename contains RFP indicators
            filename_lower = pdf_file.name.lower()
            is_rfp_related = any(re.search(pattern, filename_lower, re.IGNORECASE) for pattern in rfp_indicators)

            if doc_info or is_rfp_related:
                self.documents.append(doc_info)
                logger.debug(f"  Discovered: {pdf_file.name}")

        logger.info(f"✅ Discovered {len(self.documents)} RFP documents (scanned {pdf_count} PDFs)")
        return self.documents

    def parse_filename(self, pdf_path: Path) -> Optional[Dict]:
        """Extract structured data from filename

        Expected patterns:
        - [Seq] RFP-ID Category, Amendment N.pdf
        - Example: 01 RFP-CO-424296-CSDM, Cover Letter, Amendment 6.pdf
        """
        name = pdf_path.stem

        # Extract sequence number (optional leading digits)
        seq_match = re.match(r'^(\d+)', name)
        sequence = int(seq_match.group(1)) if seq_match else None

        # Extract RFP ID (e.g., RFP-CO-424296-CSDM, RFP-424296, etc.)
        rfp_id_match = re.search(r'RFP-[\w-]+', name, re.IGNORECASE)
        rfp_id = rfp_id_match.group(0).upper() if rfp_id_match else None

        # Extract amendment number
        amend_match = re.search(r'Amendment\s+(\d+)', name, re.IGNORECASE)
        amendment = int(amend_match.group(1)) if amend_match else None

        # Classify document type
        doc_type = self.classify_document_type(name)

        return {
            "filename": pdf_path.name,
            "path": str(pdf_path.absolute()),
            "sequence": sequence,
            "rfp_id": rfp_id,
            "amendment": amendment,
            "type": doc_type,
            "requires_manual_classification": doc_type == "unknown",
            "file_size_bytes": pdf_path.stat().st_size,
        }

    def classify_document_type(self, filename: str) -> str:
        """Classify document type based on filename keywords"""
        filename_lower = filename.lower()

        for doc_type, patterns in self.DOC_TYPE_PATTERNS.items():
            if any(re.search(pattern, filename_lower) for pattern in patterns):
                return doc_type

        return "unknown"

    def extract_metadata_from_pdfs(self) -> Dict:
        """Extract key metadata using PDF text extraction + regex"""
        logger.info("Extracting metadata from PDFs...")

        if not PDF_EXTRACTION_AVAILABLE:
            logger.warning("PDF extraction not available - skipping text-based metadata extraction")
            return self._metadata_from_filenames_only()

        # Priority: Cover letter (latest amendment)
        cover_letters = [d for d in self.documents if d["type"] == "cover_letter"]
        if not cover_letters:
            logger.warning("No cover letter found - metadata extraction will be limited")
            return self._metadata_from_filenames_only()

        latest_cover = max(cover_letters, key=lambda x: x["amendment"] or 0)
        logger.info(f"Analyzing cover letter: {latest_cover['filename']}")

        # Extract text from first 3 pages
        text = self._extract_pdf_text(latest_cover["path"], max_pages=3)

        metadata = {
            "rfp_id": latest_cover["rfp_id"] or "UNKNOWN",
            "deadline": self.extract_deadline(text),
            "contact": self.extract_contact(text),
            "client": self.extract_client(text),
            "amendments_count": max((d["amendment"] or 0 for d in self.documents), default=0),
            "total_documents": len(self.documents),
            "document_types": self.get_document_inventory(),
            "source_cover_letter": latest_cover["filename"]
        }

        return metadata

    def _metadata_from_filenames_only(self) -> Dict:
        """Fallback metadata extraction from filenames only"""
        rfp_ids = [d["rfp_id"] for d in self.documents if d["rfp_id"]]

        return {
            "rfp_id": rfp_ids[0] if rfp_ids else "UNKNOWN",
            "deadline": {"value": None, "confidence": 0.0, "method": "not_extracted"},
            "contact": {"value": None, "confidence": 0.0, "method": "not_extracted"},
            "client": {"value": None, "confidence": 0.0, "method": "not_extracted"},
            "amendments_count": max((d["amendment"] or 0 for d in self.documents), default=0),
            "total_documents": len(self.documents),
            "document_types": self.get_document_inventory(),
        }

    def _extract_pdf_text(self, pdf_path: str, max_pages: int = 3) -> str:
        """Extract text from PDF using PDFTextExtractor"""
        try:
            extractor = PDFTextExtractor()
            result = extractor.extract_text(Path(pdf_path))

            if result.get('success'):
                full_text = result.get('text', '')
                # Limit to first N pages worth of text (rough approximation)
                if max_pages and max_pages < result.get('pages', 0):
                    # Approximate chars per page
                    chars_per_page = len(full_text) // result['pages']
                    max_chars = chars_per_page * max_pages
                    return full_text[:max_chars]
                return full_text
            else:
                logger.warning(f"PDF extraction failed: {result.get('error', 'Unknown error')}")
                return ""

        except Exception as e:
            logger.error(f"Failed to extract text from {pdf_path}: {e}")
            return ""

    def extract_deadline(self, text: str) -> Dict:
        """Extract deadline with confidence scoring"""
        for pattern, confidence in self.DEADLINE_PATTERNS:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return {
                    "value": match.group(0).strip(),
                    "confidence": confidence,
                    "method": "regex",
                    "pattern": pattern[:50] + "..."  # Truncate for readability
                }

        return {"value": None, "confidence": 0.0, "method": "not_found"}

    def extract_contact(self, text: str) -> Dict:
        """Extract primary contact email with confidence scoring"""
        # Email patterns (prioritize RFP-specific emails)
        patterns = [
            (r'RFP-[\w-]+@[\w\.-]+\.\w+', 0.98),  # RFP-CO-424296@ncia.nato.int
            (r'[\w\.-]+@ncia\.nato\.int', 0.95),   # NATO-specific
            (r'[\w\.-]+@[\w\.-]+\.mil', 0.90),     # Military domains
            (r'[\w\.-]+@[\w\.-]+\.\w+', 0.70),     # Generic email
        ]

        for pattern, confidence in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                email = match.group(0).lower()
                return {
                    "value": email,
                    "confidence": confidence,
                    "method": "regex"
                }

        return {"value": None, "confidence": 0.0, "method": "not_found"}

    def extract_client(self, text: str) -> Dict:
        """Extract client/organization name with confidence scoring"""
        # Organization patterns
        patterns = [
            (r'NATO\s+Communications?\s+and\s+Information\s+Agency', 0.95),
            (r'NCI\s+Agency', 0.90),
            (r'NATO\s+[\w\s]+(?:Agency|Command|Organization)', 0.85),
        ]

        for pattern, confidence in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return {
                    "value": match.group(0).strip(),
                    "confidence": confidence,
                    "method": "regex"
                }

        return {"value": None, "confidence": 0.0, "method": "not_found"}

    def get_document_inventory(self) -> Dict[str, int]:
        """Get count of each document type"""
        inventory = {}
        for doc in self.documents:
            doc_type = doc["type"]
            inventory[doc_type] = inventory.get(doc_type, 0) + 1

        return inventory

    def generate_amendment_index(self) -> Dict:
        """Create amendment tracking matrix"""
        amendments = {}

        for doc in self.documents:
            if doc["amendment"]:
                amend_num = doc["amendment"]
                if amend_num not in amendments:
                    amendments[amend_num] = {
                        "version": amend_num,
                        "documents": [],
                        "date": None  # Could extract from Q&A if available
                    }

                amendments[amend_num]["documents"].append({
                    "type": doc["type"],
                    "filename": doc["filename"]
                })

        # Mark latest amendment
        if amendments:
            latest_num = max(amendments.keys())
            amendments[latest_num]["latest"] = True

        return amendments


def main(args):
    """Main execution"""
    logger.info(f"RFP Document Discovery starting...")
    logger.info(f"  Source directory: {args.docs_dir}")
    logger.info(f"  Output file: {args.output}")

    try:
        # Initialize discovery
        discovery = RFPDocumentDiscovery(Path(args.docs_dir))

        # Discover files
        discovery.discover_documents()

        # Extract metadata
        metadata = discovery.extract_metadata_from_pdfs()

        # Generate amendment index
        amendments = discovery.generate_amendment_index()

        # Prepare output
        output_data = {
            "discovery_timestamp": datetime.now().isoformat(),
            "source_directory": str(discovery.docs_dir.absolute()),
            "metadata": metadata,
            "amendments": amendments,
            "documents": discovery.documents
        }

        # Write output
        output_file = Path(args.output)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        with output_file.open('w') as f:
            yaml.dump(output_data, f, default_flow_style=False, sort_keys=False)

        # Summary
        logger.info("=" * 70)
        logger.info("DISCOVERY SUMMARY")
        logger.info("=" * 70)
        logger.info(f"RFP ID: {metadata['rfp_id']}")
        logger.info(f"Total Documents: {metadata['total_documents']}")
        logger.info(f"Amendments Tracked: {metadata['amendments_count']}")

        if metadata['deadline']['value']:
            logger.info(f"Deadline: {metadata['deadline']['value']} (confidence: {metadata['deadline']['confidence']:.0%})")

        if metadata['contact']['value']:
            logger.info(f"Contact: {metadata['contact']['value']} (confidence: {metadata['contact']['confidence']:.0%})")

        if metadata['client']['value']:
            logger.info(f"Client: {metadata['client']['value']} (confidence: {metadata['client']['confidence']:.0%})")

        logger.info(f"\n✅ Metadata written to {output_file}")
        logger.info("=" * 70)

        return 0

    except Exception as e:
        logger.error(f"❌ Discovery failed: {e}", exc_info=args.verbose)
        return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Discover and analyze RFP documents",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage
  python3 discover-rfp-docs.py --docs-dir /path/to/rfp/docs

  # Custom output location
  python3 discover-rfp-docs.py --docs-dir ./nato-rfp-docs --output rfp-analysis.yaml

  # Verbose logging
  python3 discover-rfp-docs.py --docs-dir ./docs --output metadata.yaml --verbose
        """
    )
    parser.add_argument(
        "--docs-dir",
        required=True,
        help="Directory containing RFP PDF documents"
    )
    parser.add_argument(
        "--output",
        default=".claude/extracted/rfp-metadata.yaml",
        help="Output YAML file path (default: .claude/extracted/rfp-metadata.yaml)"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging with stack traces"
    )

    args = parser.parse_args()

    # Set logging level based on verbose flag
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    exit(main(args))
