"""
Custom exceptions for DABC Wallet Analyzer.
"""


class DABCAnalyzerError(Exception):
    """Base exception for DABC Analyzer errors."""
    pass


class APIError(DABCAnalyzerError):
    """Raised when API requests fail."""
    pass


class ConfigError(DABCAnalyzerError):
    """Raised when configuration is invalid."""
    pass


class DirectoryNotFoundError(DABCAnalyzerError):
    """Raised when DABC assets directory file is not found."""
    pass


class WalletNotFoundError(DABCAnalyzerError):
    """Raised when wallet address is invalid or not found."""
    pass