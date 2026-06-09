# Examples

This directory contains usage examples for the DABC Wallet Analyzer.

## Basic Usage Example

```python
# examples/basic_analysis.py
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from dabc_analyzer.analyzer import DABCWalletAnalyzer

def main():
    # Example wallet address
    wallet_address = "1FZzA4kPgwvN3cCTEntiPgm2Jwq4U4Zrgt"
    
    # Initialize analyzer
    analyzer = DABCWalletAnalyzer(wallet_address)
    
    # Run analysis
    report = analyzer.analyze()
    
    # Save report
    output_file = analyzer.save_report(report)
    
    print(f"Analysis complete! Report saved to: {output_file}")

if __name__ == "__main__":
    main()
```

## Custom Configuration Example

```python
# examples/custom_config.py
from dabc_analyzer.analyzer import DABCWalletAnalyzer
from dabc_analyzer.config import Config

def main():
    # Custom configuration
    config = Config({
        'api_timeout': 60,
        'api_retries': 5,
        'max_page_size': 1000,
        'output_directory': 'my_reports'
    })
    
    analyzer = DABCWalletAnalyzer("1FZzA4kPgwvN3cCTEntiPgm2Jwq4U4Zrgt", config)
    report = analyzer.analyze()
    output_file = analyzer.save_report(report, "custom_analysis.txt")
    
    print(f"Custom analysis saved to: {output_file}")

if __name__ == "__main__":
    main()
```