#!/usr/bin/env python3
"""
DABC Wallet Analyzer - Professional Distribution Version
========================================================

Analyze Drooling Ape Bus Club (DABC) assets in any Counterparty wallet.

This script provides a simple interface to the professional DABC Wallet Analyzer.
For advanced options, use the CLI module directly.

Quick Start:
    python main.py

Author: DABC Community
Version: 1.0.0
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from dabc_analyzer.analyzer import DABCWalletAnalyzer
from dabc_analyzer.config import Config
from dabc_analyzer.exceptions import DABCAnalyzerError


def main():
    """Main entry point with simple interface."""
    print("🎯 DABC Wallet Analyzer v1.0.0")
    print("=" * 50)
    print("Professional Drooling Ape Bus Club Asset Analysis")
    print()
    
    # Get wallet address from user
    while True:
        wallet_address = input("Enter Bitcoin wallet address to analyze: ").strip()
        if wallet_address:
            break
        print("❌ Please enter a valid wallet address.")
    
    try:
        print(f"\\n🔍 Analyzing wallet: {wallet_address}")
        print("📡 Fetching data from TokenScan API...")
        
        # Initialize analyzer with default configuration
        analyzer = DABCWalletAnalyzer(wallet_address)
        
        # Perform analysis
        report = analyzer.analyze()
        
        # Save report
        output_file = analyzer.save_report(report)
        
        # Display results
        print("\\n" + "=" * 100)
        print(report)
        print("\\n" + "=" * 100)
        print(f"📝 Complete report saved to: {output_file}")
        
    except KeyboardInterrupt:
        print("\\n⚠️  Analysis interrupted by user")
        
    except DABCAnalyzerError as e:
        print(f"\\n❌ Analysis error: {e}")
        
    except Exception as e:
        print(f"\\n❌ Unexpected error: {e}")
        print("Please check your internet connection and wallet address.")


if __name__ == "__main__":
    main()