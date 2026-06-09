#!/bin/bash
# DABC Wallet Analyzer - Professional Run Script
# ===============================================

set -e

echo "🎯 DABC Wallet Analyzer v1.0.0"
echo "=============================="

# Check Python version
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Error: Python $required_version or higher required. Found: $python_version"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install/update dependencies
echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

# Run the analyzer
echo "🚀 Starting DABC Wallet Analyzer..."
echo ""

if [ $# -eq 0 ]; then
    # Interactive mode
    PYTHONPATH="$(pwd)/src" python3 main.py
else
    # CLI mode with arguments
    PYTHONPATH="$(pwd)/src" python3 -m dabc_analyzer.cli "$@"
fi