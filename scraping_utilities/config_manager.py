"""
Configuration management for scraping utilities.
"""

import yaml
import os
from pathlib import Path
from typing import Dict, Any, Optional, Union


class ConfigManager:
    """
    Manages configuration for scraping utilities.
    
    Supports YAML files, environment variables, and direct parameter overrides.
    """
    
    DEFAULT_CONFIG = {
        'site': {
            'name': 'Document Portal',
            'base_url': '',
            'document_path': '',
            'categories': []
        },
        'behavior': {
            'delays': {
                'min': 2,
                'max': 8,
                'between_categories': 10
            },
            'scrolling': True,
            'mouse_movements': True,
            'simulate_reading': True
        },
        'download': {
            'folder': './downloads',
            'organize_by_category': True,
            'skip_existing': True,
            'max_file_size': '100MB',
            'allowed_file_types': ['.pdf', '.doc', '.docx', '.txt', '.csv', '.xlsx']
        },
        'rate_limiting': {
            'requests_per_minute': 12,
            'adaptive': True,
            'respect_server_load': True,
            'max_concurrent': 1
        },
        'stealth': {
            'user_agents': [
                'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            ],
            'rotate_user_agent': True,
            'avoid_detection': True
        },
        'logging': {
            'level': 'INFO',
            'directory': './logs',
            'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        },
        'error_handling': {
            'max_retries': 3,
            'retry_delays': [5, 15, 30],
            'continue_on_error': True
        }
    }
    
    def __init__(self, config_file: Optional[str] = None, **kwargs):
        """
        Initialize configuration manager.
        
        Args:
            config_file: Path to YAML configuration file
            **kwargs: Direct configuration overrides
        """
        self.config_file = config_file
        self.config = self.DEFAULT_CONFIG.copy()
        
        # Load from file if provided
        if config_file and Path(config_file).exists():
            self.load_from_file(config_file)
            
        # Apply environment variable overrides
        self.load_from_env()
        
        # Apply direct parameter overrides
        self.apply_overrides(kwargs)
        
    def load_from_file(self, config_file: str):
        """Load configuration from YAML file"""
        try:
            with open(config_file, 'r') as f:
                file_config = yaml.safe_load(f)
                if file_config:
                    self.config = self._deep_merge(self.config, file_config)
        except Exception as e:
            raise ValueError(f"Error loading config file {config_file}: {e}")
            
    def load_from_env(self):
        """Load configuration from environment variables"""
        # Map environment variables to config keys
        env_mappings = {
            'SCRAPER_BASE_URL': 'site.base_url',
            'SCRAPER_DOWNLOAD_FOLDER': 'download.folder',
            'SCRAPER_LOG_LEVEL': 'logging.level',
            'SCRAPER_MAX_RETRIES': 'error_handling.max_retries',
            'SCRAPER_REQUESTS_PER_MINUTE': 'rate_limiting.requests_per_minute'
        }
        
        for env_var, config_key in env_mappings.items():
            value = os.getenv(env_var)
            if value:
                self.set(config_key, value)
                
    def apply_overrides(self, overrides: Dict[str, Any]):
        """Apply direct configuration overrides"""
        for key, value in overrides.items():
            self.set(key, value)
            
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value using dot notation.
        
        Args:
            key: Configuration key in dot notation (e.g., 'site.base_url')
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        value = self.config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
            
    def set(self, key: str, value: Any):
        """
        Set configuration value using dot notation.
        
        Args:
            key: Configuration key in dot notation
            value: Value to set
        """
        keys = key.split('.')
        config = self.config
        
        # Navigate to the parent of the target key
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
            
        # Set the final value
        config[keys[-1]] = value
        
    def _deep_merge(self, base: Dict, override: Dict) -> Dict:
        """Deep merge two dictionaries"""
        result = base.copy()
        
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value
                
        return result
        
    def save_to_file(self, filename: str):
        """Save current configuration to YAML file"""
        with open(filename, 'w') as f:
            yaml.dump(self.config, f, default_flow_style=False, indent=2)
            
    def validate(self) -> bool:
        """Validate configuration for required fields"""
        required_fields = [
            'site.base_url',
            'download.folder'
        ]
        
        for field in required_fields:
            if not self.get(field):
                raise ValueError(f"Required configuration field missing: {field}")
                
        return True
        
    def get_user_agent(self) -> str:
        """Get a user agent string (random if rotation enabled)"""
        user_agents = self.get('stealth.user_agents', [])
        if not user_agents:
            return 'Mozilla/5.0 (compatible; DocumentScraper/1.0)'
            
        if self.get('stealth.rotate_user_agent', True):
            import random
            return random.choice(user_agents)
        else:
            return user_agents[0]
            
    def __str__(self) -> str:
        """String representation of configuration"""
        return f"ConfigManager(file={self.config_file}, site={self.get('site.name')})"
