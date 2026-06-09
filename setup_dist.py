#!/usr/bin/env python3
"""
Setup script for DABC Wallet Analyzer
=====================================

This script sets up the professional DABC Wallet Analyzer for distribution.
"""

import os
import sys
from pathlib import Path


def create_setup():
    """Create setup.py for professional distribution."""
    setup_content = '''from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="dabc-wallet-analyzer",
    version="1.0.0",
    author="DABC Community",
    author_email="community@dabc.io",
    description="Professional analyzer for Drooling Ape Bus Club (DABC) assets in Counterparty wallets",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/dabc/wallet-analyzer",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    package_data={
        "": ["data/dabc_assets.txt"],
    },
    include_package_data=True,
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Financial and Insurance Industry",
        "Topic :: Office/Business :: Financial",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "dabc-analyzer=dabc_analyzer.cli:main",
        ],
    },
    keywords="bitcoin counterparty nft blockchain cryptocurrency wallet analysis dabc",
    project_urls={
        "Bug Reports": "https://github.com/dabc/wallet-analyzer/issues",
        "Source": "https://github.com/dabc/wallet-analyzer",
        "Documentation": "https://github.com/dabc/wallet-analyzer/docs",
    },
)'''
    
    with open("setup.py", "w") as f:
        f.write(setup_content)
    
    print("✅ Created setup.py for professional distribution")


def create_manifest():
    """Create MANIFEST.in for package data."""
    manifest_content = '''include README.md
include LICENSE
include requirements.txt
include data/dabc_assets.txt
recursive-include docs *
recursive-include examples *
recursive-exclude tests *
recursive-exclude * __pycache__
recursive-exclude * *.py[co]'''
    
    with open("MANIFEST.in", "w") as f:
        f.write(manifest_content)
    
    print("✅ Created MANIFEST.in for package data")


def create_pyproject():
    """Create pyproject.toml for modern Python packaging."""
    pyproject_content = '''[build-system]
requires = ["setuptools>=45", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "dabc-wallet-analyzer"
version = "1.0.0"
description = "Professional analyzer for Drooling Ape Bus Club (DABC) assets"
readme = "README.md"
requires-python = ">=3.8"
license = {text = "MIT"}
authors = [
    {name = "DABC Community", email = "community@dabc.io"}
]
keywords = ["bitcoin", "counterparty", "nft", "blockchain", "cryptocurrency", "wallet", "analysis", "dabc"]
classifiers = [
    "Development Status :: 5 - Production/Stable",
    "Intended Audience :: Financial and Insurance Industry", 
    "Topic :: Office/Business :: Financial",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]

dependencies = [
    "requests>=2.28.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-cov>=4.0.0",
    "black>=22.0.0",
    "flake8>=4.0.0",
]

[project.urls]
Homepage = "https://github.com/dabc/wallet-analyzer"
Documentation = "https://github.com/dabc/wallet-analyzer/docs"
Repository = "https://github.com/dabc/wallet-analyzer.git"
"Bug Tracker" = "https://github.com/dabc/wallet-analyzer/issues"

[project.scripts]
dabc-analyzer = "dabc_analyzer.cli:main"

[tool.setuptools.packages.find]
where = ["src"]

[tool.setuptools.package-data]
"*" = ["data/dabc_assets.txt"]'''
    
    with open("pyproject.toml", "w") as f:
        f.write(pyproject_content)
    
    print("✅ Created pyproject.toml for modern packaging")


def create_run_script():
    """Create professional run script."""
    run_script = '''#!/bin/bash
# DABC Wallet Analyzer - Professional Run Script
# ===============================================

set -e

echo "🎯 DABC Wallet Analyzer v1.0.0"
echo "=============================="

# Check Python version
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
required_version="3.8"

if [ "$(printf '%s\\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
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
fi'''
    
    with open("run.sh", "w") as f:
        f.write(run_script)
    
    # Make executable
    os.chmod("run.sh", 0o755)
    
    print("✅ Created run.sh script")


def create_windows_batch():
    """Create Windows batch file."""
    batch_content = '''@echo off
REM DABC Wallet Analyzer - Windows Run Script
REM ==========================================

echo 🎯 DABC Wallet Analyzer v1.0.0
echo ==============================

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python not found. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\\Scripts\\activate.bat

REM Install/update dependencies
echo 📥 Installing dependencies...
pip install -q --upgrade pip
pip install -q -r requirements.txt

REM Run the analyzer
echo 🚀 Starting DABC Wallet Analyzer...
echo.

if "%~1"=="" (
    REM Interactive mode
    set PYTHONPATH=%cd%\\src
    python main.py
) else (
    REM CLI mode with arguments
    set PYTHONPATH=%cd%\\src
    python -m dabc_analyzer.cli %*
)

pause'''
    
    with open("run.bat", "w") as f:
        f.write(batch_content)
    
    print("✅ Created run.bat for Windows")


def main():
    """Main setup function."""
    print("🏗️  Setting up DABC Wallet Analyzer for professional distribution...")
    print()
    
    # Create packaging files
    create_setup()
    create_manifest()
    create_pyproject()
    
    # Create run scripts
    create_run_script()
    create_windows_batch()
    
    print()
    print("🎉 Professional setup complete!")
    print()
    print("📋 Distribution ready files:")
    print("   • setup.py - Traditional setuptools")
    print("   • pyproject.toml - Modern packaging") 
    print("   • MANIFEST.in - Package data")
    print("   • run.sh - Unix/Linux launcher")
    print("   • run.bat - Windows launcher")
    print()
    print("🚀 Quick start:")
    print("   • Unix/Linux: ./run.sh")
    print("   • Windows: run.bat")
    print("   • Python: python main.py")
    print()
    print("📦 To build distribution:")
    print("   pip install build")
    print("   python -m build")


if __name__ == "__main__":
    main()