#!/usr/bin/env python3
"""
DABC Wallet Analyzer - Demo Script
==================================

Demonstrates the professional DABC analyzer with a test wallet.
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from dabc_analyzer.analyzer import DABCWalletAnalyzer
from dabc_analyzer.config import Config
from dabc_analyzer.exceptions import DABCAnalyzerError


def main():
    """Demo the analyzer with a known wallet."""
    print("🎯 DABC Wallet Analyzer v1.0.0 - DEMO")
    print("=" * 60)
    print("Professional Drooling Ape Bus Club Asset Analysis")
    print()
    
    # Use the known wallet with DABC assets
    wallet_address = "1FZzA4kPgwvN3cCTEntiPgm2Jwq4U4Zrgt"
    
    try:
        print(f"🔍 Analyzing wallet: {wallet_address}")
        print("📡 Fetching data from TokenScan API...")
        print()
        
        # Initialize analyzer with default configuration
        analyzer = DABCWalletAnalyzer(wallet_address)
        
        # Perform analysis
        report = analyzer.analyze()
        
        # Save report
        output_file = analyzer.save_report(report)
        
        # Display results
        print("=" * 100)
        print(report)
        print("=" * 100)
        print(f"📝 Complete report saved to: {output_file}")
        print()
        print("✅ Analysis completed successfully!")
        
    except KeyboardInterrupt:
        print("\n⚠️  Analysis interrupted by user")
        
    except DABCAnalyzerError as e:
        print(f"\n❌ Analysis error: {e}")
        
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Please check your internet connection and try again.")


if __name__ == "__main__":
    main()