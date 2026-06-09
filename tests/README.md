# Tests

Unit tests for the DABC Wallet Analyzer.

## Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest

# Run with coverage
pytest --cov=src/dabc_analyzer

# Run specific test
pytest tests/test_analyzer.py
```

## Test Structure

```
tests/
├── __init__.py
├── test_analyzer.py      # Main analyzer tests
├── test_config.py        # Configuration tests
├── test_exceptions.py    # Exception handling tests
└── fixtures/
    └── sample_data.json  # Test data
```

## Writing Tests

When contributing, please include tests for new functionality:

```python
import pytest
from src.dabc_analyzer.analyzer import DABCWalletAnalyzer
from src.dabc_analyzer.config import Config

def test_analyzer_initialization():
    analyzer = DABCWalletAnalyzer("test_address")
    assert analyzer.wallet_address == "test_address"
    assert isinstance(analyzer.config, Config)
```