"""
Configuration management for DABC Wallet Analyzer.
"""

import os
from typing import Optional, Dict, Any
from .exceptions import ConfigError


class Config:
    """Configuration class for DABC Wallet Analyzer."""
    
    def __init__(self, config_dict: Optional[Dict[str, Any]] = None):
        """Initialize configuration with optional dictionary override."""
        self._config = config_dict or {}
        self._load_defaults()
    
    def _load_defaults(self):
        """Load default configuration values."""
        defaults = {
            'api_base_url': 'https://tokenscan.io',
            'api_timeout': 30,
            'api_retries': 3,
            'api_delay': 0.5,
            'max_page_size': 500,
            'assets_directory': 'data/dabc_assets.txt',
            'output_directory': 'output',
            'log_level': 'INFO',
            'log_format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        }
        
        for key, default_value in defaults.items():
            if key not in self._config:
                # Check for environment variable override
                env_key = f"DABC_{key.upper()}"
                env_value = os.getenv(env_key)
                if env_value is not None:
                    # Convert string env vars to appropriate types
                    if key in ['api_timeout', 'api_retries', 'max_page_size']:
                        try:
                            self._config[key] = int(env_value)
                        except ValueError:
                            raise ConfigError(f"Invalid integer value for {env_key}: {env_value}")
                    elif key == 'api_delay':
                        try:
                            self._config[key] = float(env_value)
                        except ValueError:
                            raise ConfigError(f"Invalid float value for {env_key}: {env_value}")
                    else:
                        self._config[key] = env_value
                else:
                    self._config[key] = default_value
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by key."""
        return self._config.get(key, default)
    
    def set(self, key: str, value: Any):
        """Set configuration value."""
        self._config[key] = value
    
    def validate(self):
        """Validate configuration values."""
        required_keys = ['api_base_url', 'assets_directory']
        for key in required_keys:
            if not self._config.get(key):
                raise ConfigError(f"Required configuration key '{key}' is missing or empty")
        
        # Validate numeric values
        if self._config.get('api_timeout', 0) <= 0:
            raise ConfigError("api_timeout must be positive")
        
        if self._config.get('api_retries', 0) < 1:
            raise ConfigError("api_retries must be at least 1")
        
        if self._config.get('max_page_size', 0) <= 0:
            raise ConfigError("max_page_size must be positive")
    
    @property
    def api_base_url(self) -> str:
        """Get API base URL."""
        return self._config['api_base_url']
    
    @property
    def api_timeout(self) -> int:
        """Get API timeout in seconds."""
        return self._config['api_timeout']
    
    @property
    def api_retries(self) -> int:
        """Get number of API retries."""
        return self._config['api_retries']
    
    @property
    def api_delay(self) -> float:
        """Get delay between API requests."""
        return self._config['api_delay']
    
    @property
    def max_page_size(self) -> int:
        """Get maximum page size for API requests."""
        return self._config['max_page_size']
    
    @property
    def assets_directory(self) -> str:
        """Get path to DABC assets directory file."""
        return self._config['assets_directory']
    
    @property
    def output_directory(self) -> str:
        """Get output directory path."""
        return self._config['output_directory']
    
    @property
    def log_level(self) -> str:
        """Get logging level."""
        return self._config['log_level']
    
    @property
    def log_format(self) -> str:
        """Get logging format."""
        return self._config['log_format']