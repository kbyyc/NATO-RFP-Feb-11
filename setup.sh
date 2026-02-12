#!/bin/bash
# RFP Toolkit Setup Script
# Creates virtual environment and installs dependencies

set -e

echo "=================================================="
echo "  RFP Toolkit Setup"
echo "=================================================="
echo ""

# Check if virtual environment exists
if [ -d ".venv" ]; then
    echo "✅ Virtual environment already exists (.venv)"
else
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
    echo "✅ Virtual environment created"
fi

echo ""
echo "📥 Installing dependencies..."
source .venv/bin/activate

pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt

echo "✅ Dependencies installed"
echo ""
echo "=================================================="
echo "  Setup Complete!"
echo "=================================================="
echo ""
echo "To activate the virtual environment:"
echo "  source .venv/bin/activate"
echo ""
echo "To test document discovery:"
echo "  python3 tools/discover-rfp-docs.py --docs-dir /path/to/rfp/docs"
echo ""
echo "To deactivate:"
echo "  deactivate"
echo ""
