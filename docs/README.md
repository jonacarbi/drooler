# Documentation

Comprehensive documentation for the DABC Wallet Analyzer.

## Table of Contents

1. [Installation Guide](installation.md)
2. [Configuration](configuration.md)
3. [API Reference](api_reference.md)
4. [Troubleshooting](troubleshooting.md)
5. [Contributing](contributing.md)

## Quick Links

- [Getting Started](../README.md#quick-start)
- [Usage Examples](../examples/)
- [API Documentation](api_reference.md)

## Architecture Overview

The DABC Wallet Analyzer is built with a modular architecture:

```
┌─────────────────┐
│   CLI/Main      │  ← Entry points
├─────────────────┤
│   Analyzer      │  ← Core analysis logic
├─────────────────┤
│   Config        │  ← Configuration management
├─────────────────┤
│   Exceptions    │  ← Error handling
└─────────────────┘
```

### Key Components

- **Analyzer**: Main logic for wallet analysis and reporting
- **Config**: Configuration management with environment variable support
- **CLI**: Command-line interface for professional usage
- **Exceptions**: Custom exception classes for error handling

### Data Flow

1. **Input**: Wallet address and configuration
2. **API Calls**: Fetch wallet data with pagination
3. **Filtering**: Identify DABC assets from wallet holdings
4. **Calculation**: Compute totals and statistics
5. **Reporting**: Generate comprehensive analysis report
6. **Output**: Save report to file system

## Professional Features

- **Robust Error Handling**: Graceful API failure recovery
- **Pagination Support**: Handle wallets with 1000+ assets
- **Rate Limiting**: Respect API limits with built-in delays
- **Configurable**: Environment variables and custom configs
- **Logging**: Comprehensive logging with multiple levels
- **Validation**: Input validation and sanity checks