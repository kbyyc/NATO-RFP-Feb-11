#!/usr/bin/env python3
"""
Create Lead Proponent Package (Example)
Demonstrates how to package proposal documents into a deliverable structure.
"""

import subprocess
from pathlib import Path
import shutil
import sys
import argparse

def convert_md_to_docx(md_file: Path, output_dir: Path, title: str) -> bool:
    """Convert markdown to DOCX using pandoc"""
    if not md_file.exists():
        print(f"⚠️  Source file not found: {md_file}")
        return False

    output_file = output_dir / f"{title}.docx"

    try:
        subprocess.run([
            'pandoc',
            str(md_file),
            '-o', str(output_file),
            '--toc',
            '--toc-depth=3',
            '--number-sections',
            '-V', 'geometry:margin=1in',
            '-V', 'fontsize=11pt',
            '--wrap=preserve',
            '-f', 'markdown+hard_line_breaks'
        ], check=True, capture_output=True, text=True)

        print(f"✅ Created: {output_file.name}")
        return True

    except subprocess.CalledProcessError as e:
        print(f"❌ Conversion failed for {title}: {e.stderr}")
        return False
    except FileNotFoundError:
        print(f"❌ Pandoc not found. Install with: brew install pandoc")
        return False

def main():
    parser = argparse.ArgumentParser(description="Create Lead Proponent Package")
    parser.add_argument("--source", default=".claude/proposal", help="Source directory")
    parser.add_argument("--output", default="lead_package", help="Output directory")
    args = parser.parse_args()

    print("📦 Creating Lead Proponent Package (Example)")
    print("=" * 60)

    # Create output directories
    package_dir = Path(args.output)
    package_dir.mkdir(exist_ok=True)

    source_dir = Path(args.source)

    success_count = 0
    total_count = 0

    # Example: List of files to find and convert
    # Ideally this would be dynamic or config-driven
    files_to_process = [
        ("01-TEAMS.md", "01-TEAM-CREDENTIALS"),
        ("02-METHODOLOGY.md", "02-METHODOLOGY"),
        ("03-PRICING.md", "03-PRICING")
    ]

    for md_name, docx_name in files_to_process:
        md_path = source_dir / md_name
        if md_path.exists():
            print(f"\nProcessing {md_name}...")
            total_count += 1
            if convert_md_to_docx(md_path, package_dir, docx_name):
                success_count += 1

    print("\n" + "=" * 60)
    print(f"📊 Summary")
    print(f"✅ Created: {success_count}/{total_count} files")
    print(f"📁 Output: {package_dir.absolute()}")

if __name__ == "__main__":
    main()
