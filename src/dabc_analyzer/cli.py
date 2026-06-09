#!/usr/bin/env python3
"""
DABC Wallet Analyzer CLI
========================

Professional command-line interface for analyzing DABC wallet holdings.

Usage:
    python -m dabc_analyzer.cli <wallet_address> [options]
    
Examples:
    # Basic analysis
    python -m dabc_analyzer.cli 1FZzA4kPgwvN3cCTEntiPgm2Jwq4U4Zrgt
    
    # Save to custom file
    python -m dabc_analyzer.cli 1FZzA4kPgwvN3cCTEntiPgm2Jwq4U4Zrgt --output my_analysis.txt
    
    # Enable debug logging
    python -m dabc_analyzer.cli 1FZzA4kPgwvN3cCTEntiPgm2Jwq4U4Zrgt --verbose
"""

import argparse
import sys
import os
import logging
from typing import Optional

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from dabc_analyzer.analyzer import DABCWalletAnalyzer
from dabc_analyzer.config import Config
from dabc_analyzer.exceptions import DABCAnalyzerError


def create_parser() -> argparse.ArgumentParser:
    """Create command line argument parser."""
    parser = argparse.ArgumentParser(
        description="Analyze Drooling Ape Bus Club (DABC) assets in a Counterparty wallet",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    
    parser.add_argument(
        "wallet_address",
        help="Bitcoin wallet address to analyze"
    )
    
    parser.add_argument(
        "--output", "-o",
        type=str,
        help="Output file path (default: auto-generated timestamp)"
    )
    
    parser.add_argument(
        "--assets-file",
        type=str,
        default="data/dabc_assets.txt",
        help="Path to DABC assets directory file (default: data/dabc_assets.txt)"
    )
    
    parser.add_argument(
        "--output-dir",
        type=str,
        default="output",
        help="Output directory for reports (default: output)"
    )
    
    parser.add_argument(
        "--api-timeout",
        type=int,
        default=30,
        help="API request timeout in seconds (default: 30)"
    )
    
    parser.add_argument(
        "--api-retries",
        type=int,
        default=3,
        help="Number of API retry attempts (default: 3)"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Suppress all output except errors"
    )
    
    parser.add_argument(
        "--version",
        action="version",
        version="DABC Wallet Analyzer v1.0.0"
    )
    
    return parser


def setup_logging(verbose: bool = False, quiet: bool = False):
    """Configure logging based on command line options."""
    if quiet:
        level = logging.ERROR
    elif verbose:
        level = logging.DEBUG
    else:
        level = logging.INFO
    
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def validate_wallet_address(address: str) -> bool:
    """Basic validation of Bitcoin wallet address format."""
    if not address:
        return False
    
    # Basic length and character checks for Bitcoin addresses
    if len(address) < 26 or len(address) > 35:
        return False
    
    # Must start with 1, 3, or bc1
    if not (address.startswith('1') or address.startswith('3') or address.startswith('bc1')):
        return False
    
    return True


def main():
    """Main CLI entry point."""
    parser = create_parser()
    args = parser.parse_args()
    
    # Setup logging
    setup_logging(args.verbose, args.quiet)
    logger = logging.getLogger(__name__)
    
    try:
        # Validate wallet address
        if not validate_wallet_address(args.wallet_address):
            logger.error(f"Invalid wallet address format: {args.wallet_address}")
            sys.exit(1)
        
        # Create configuration
        config_dict = {
            'assets_directory': args.assets_file,
            'output_directory': args.output_dir,
            'api_timeout': args.api_timeout,
            'api_retries': args.api_retries,
            'log_level': 'DEBUG' if args.verbose else 'ERROR' if args.quiet else 'INFO'
        }
        
        config = Config(config_dict)
        
        # Verify assets file exists
        if not os.path.exists(args.assets_file):
            logger.error(f"DABC assets file not found: {args.assets_file}")
            logger.error("Please ensure the DABC assets directory file exists.")
            sys.exit(1)
        
        if not args.quiet:
            print("🔍 DABC Wallet Analyzer v1.0.0")
            print("=" * 50)
            print(f"Analyzing wallet: {args.wallet_address}")
            print(f"Assets file: {args.assets_file}")
            print(f"Output directory: {args.output_dir}")
            print()
        
        # Initialize analyzer
        analyzer = DABCWalletAnalyzer(args.wallet_address, config)
        
        # Perform analysis
        if not args.quiet:
            print("📡 Fetching wallet data from TokenScan API...")
        
        report = analyzer.analyze()
        
        # Save report
        output_file = analyzer.save_report(report, args.output)
        
        # Display results
        if not args.quiet:
            print()
            print(report)
            print()
            print(f"📝 Full report saved to: {output_file}")
        else:
            # In quiet mode, just output the file path
            print(output_file)
        
    except KeyboardInterrupt:
        if not args.quiet:
            print("\\n⚠️  Analysis interrupted by user")
        sys.exit(130)
        
    except DABCAnalyzerError as e:
        logger.error(f"Analysis error: {e}")
        sys.exit(1)
        
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()