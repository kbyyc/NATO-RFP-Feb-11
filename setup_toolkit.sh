#!/bin/bash

# setup_toolkit.sh
# Automates the installation of dependencies for the RFP Toolkit.

set -e

echo "🔧 Starting RFP Toolkit Setup..."

# Check for Python 3
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 and try again."
    exit 1
fi

echo "✅ Python 3 detected."

# Get the directory of this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Upgrade pip
echo "📦 Upgrading pip..."
python3 -m pip install --upgrade pip

# Install Python requirements
if [ -f "requirements.txt" ]; then
    echo "📦 Installing Python dependencies from requirements.txt..."
    python3 -m pip install -r requirements.txt
else
    echo "⚠️ requirements.txt not found!"
    exit 1
fi

# Install Playwright browsers
if command -v playwright &> /dev/null; then
    echo "🎭 Installing Playwright browsers..."
    playwright install chromium
else
    echo "⚠️ Playwright not found in path even after pip install. Attempting module run..."
    python3 -m playwright install chromium
fi

echo "✅ RFP Toolkit Setup Complete! You can now run '/plan-rfp' and other tools."
