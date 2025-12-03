"""
用于加载和验证配置的配置管理器。
"""

import os
from pathlib import Path
from typing import Dict, Any, Optional, Union
from dotenv import load_dotenv
import json
import yaml

from .models import AppConfig, DatabaseConfig, APIConfig, TemplateConfig, LoggingConfig
from ..exceptions import ConfigurationError
from ..logging import get_logger

logger = get_logger(__name__)


class ConfigManager:
    """从各种来源管理应用程序配置。"""

    def __init__(
        self,
        config_file: Optional[str] = None,
        env_file: Optional[str] = None,
        env_prefix: str = "SWAGGER_"
    ):
        """
        初始化配置管理器。

        参数:
            config_file: 配置文件路径（YAML/JSON）
            env_file: 环境文件路径
            env_prefix: 环境变量前缀
        """
        self.config_file = config_file or self._find_config_file()
        self.env_file = env_file or self._find_env_file()
        self.env_prefix = env_prefix
        self._config: Optional[AppConfig] = None
        self._config_sources = []

    def _find_config_file(self) -> Optional[str]:
        """在当前目录中查找配置文件。"""
        for filename in ["swagger-config.yaml", "swagger-config.yml", "swagger-config.json", "config.yaml", "config.json"]:
            if Path(filename).exists():
                return filename
        return None

    def _find_env_file(self) -> Optional[str]:
        """在当前目录中查找环境文件。"""
        for filename in [".env", ".env.local", ".env.production"]:
            if Path(filename).exists():
                return filename
        return None

    def load_config(self) -> AppConfig:
        """
        Load configuration from all sources in order of precedence:
        1. Environment variables
        2. Configuration file
        3. Default values

        Returns:
            Loaded and validated configuration
        """
        if self._config is not None:
            return self._config

        config_data = {}

        # Load from environment variables (highest precedence)
        env_config = self._load_from_env()
        if env_config:
            config_data.update(env_config)
            self._config_sources.append("environment")

        # Load from configuration file
        file_config = self._load_from_file()
        if file_config:
            # Deep merge with environment variables taking precedence
            config_data = self._deep_merge(file_config, config_data)
            self._config_sources.append("file")

        # Create and validate configuration
        try:
            self._config = AppConfig(**config_data)
            logger.info(
                "Configuration loaded",
                sources=self._config_sources,
                config_file=self.config_file,
                env_file=self.env_file
            )
            return self._config
        except Exception as e:
            raise ConfigurationError(f"Invalid configuration: {str(e)}")

    def _load_from_env(self) -> Dict[str, Any]:
        """Load configuration from environment variables."""
        # Load dotenv file if exists
        if self.env_file and Path(self.env_file).exists():
            load_dotenv(self.env_file)
            self._config_sources.append(f"env_file:{self.env_file}")

        config = {}

        # Database configuration
        config["database"] = {
            "host": self._get_env_var("DB_HOST", "localhost"),
            "port": int(self._get_env_var("DB_PORT", "5432")),
            "name": self._get_env_var("DB_NAME", "swagger_db"),
            "user": self._get_env_var("DB_USER", "user"),
            "password": self._get_env_var("DB_PASSWORD", ""),
        }

        # API configuration
        config["api"] = {
            "base_url": self._get_env_var("API_BASE_URL", "http://localhost:8000"),
            "timeout": int(self._get_env_var("API_TIMEOUT", "30")),
            "headers": self._parse_headers_from_env(),
            "retries": int(self._get_env_var("API_RETRIES", "3")),
        }

        # Template configuration
        config["template"] = {
            "engine": self._get_env_var("TEMPLATE_ENGINE", "mustache"),
            "cache_templates": self._get_env_var("CACHE_TEMPLATES", "true").lower() == "true",
            "template_dirs": self._get_env_var("TEMPLATE_DIRS", "templates").split(","),
        }

        # Logging configuration
        config["logging"] = {
            "level": self._get_env_var("LOG_LEVEL", "INFO"),
            "format": self._get_env_var("LOG_FORMAT", "json"),
            "file_path": self._get_env_var("LOG_FILE"),
        }

        return config

    def _load_from_file(self) -> Dict[str, Any]:
        """Load configuration from file."""
        if not self.config_file or not Path(self.config_file).exists():
            return {}

        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                if self.config_file.endswith(('.yaml', '.yml')):
                    return yaml.safe_load(f) or {}
                elif self.config_file.endswith('.json'):
                    return json.load(f) or {}
                else:
                    raise ConfigurationError(f"Unsupported config file format: {self.config_file}")
        except Exception as e:
            raise ConfigurationError(f"Failed to load config file {self.config_file}: {str(e)}")

    def _get_env_var(self, key: str, default: Optional[str] = None) -> Optional[str]:
        """Get environment variable with prefix."""
        full_key = f"{self.env_prefix}{key}"
        return os.getenv(full_key) or os.getenv(key) or default

    def _parse_headers_from_env(self) -> Dict[str, str]:
        """Parse custom headers from environment variables."""
        headers = {}

        # Parse HEADER_* environment variables
        for key, value in os.environ.items():
            if key.startswith(f"{self.env_prefix}HEADER_") or key.startswith("HEADER_"):
                header_name = key.split("HEADER_", 1)[1].lower().replace("_", "-")
                headers[header_name] = value

        return headers

    def _deep_merge(self, base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
        """Deep merge two dictionaries."""
        result = base.copy()

        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value

        return result

    def save_config(self, config: AppConfig, file_path: Optional[str] = None):
        """
        Save configuration to file.

        Args:
            config: Configuration to save
            file_path: File path to save to (optional)
        """
        save_path = Path(file_path or self.config_file or "swagger-config.yaml")
        save_path.parent.mkdir(parents=True, exist_ok=True)

        config_dict = config.dict()

        try:
            if save_path.suffix in ['.yaml', '.yml']:
                with open(save_path, 'w', encoding='utf-8') as f:
                    yaml.dump(config_dict, f, default_flow_style=False, indent=2)
            else:
                with open(save_path, 'w', encoding='utf-8') as f:
                    json.dump(config_dict, f, indent=2, ensure_ascii=False)
        except Exception as e:
            raise ConfigurationError(f"Failed to save config to {save_path}: {str(e)}")

    def create_example_config(self, file_path: str = "swagger-config.example.yaml"):
        """
        Create an example configuration file.

        Args:
            file_path: Path for the example file
        """
        example_config = {
            "database": {
                "host": "localhost",
                "port": 5432,
                "name": "swagger_db",
                "user": "user",
                "password": "password"
            },
            "api": {
                "base_url": "https://api.example.com",
                "timeout": 30,
                "headers": {
                    "authorization": "Bearer token",
                    "user-agent": "swagger-parser/2.0.0"
                },
                "retries": 3
            },
            "template": {
                "engine": "mustache",
                "cache_templates": true,
                "template_dirs": ["templates"]
            },
            "logging": {
                "level": "INFO",
                "format": "json",
                "file_path": "logs/swagger-parser.log"
            }
        }

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                yaml.dump(example_config, f, default_flow_style=False, indent=2)

            logger.info(f"Example configuration created at {file_path}")
        except Exception as e:
            logger.error(f"Failed to create example config: {str(e)}")

    def validate_config(self, config: AppConfig) -> bool:
        """
        Validate configuration.

        Args:
            config: Configuration to validate

        Returns:
            True if valid
        """
        try:
            # Validate database config
            if config.database.port <= 0 or config.database.port > 65535:
                raise ConfigurationError("Database port must be between 1 and 65535")

            # Validate API config
            if config.api.timeout <= 0:
                raise ConfigurationError("API timeout must be positive")

            # Validate logging level
            valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
            if config.logging.level.upper() not in valid_levels:
                raise ConfigurationError(f"Invalid log level: {config.logging.level}")

            return True

        except Exception as e:
            logger.error(f"Configuration validation failed: {str(e)}")
            return False

    def get_config_info(self) -> Dict[str, Any]:
        """Get information about current configuration."""
        return {
            "config_file": self.config_file,
            "env_file": self.env_file,
            "env_prefix": self.env_prefix,
            "sources": self._config_sources,
            "is_loaded": self._config is not None
        }


# Global configuration instance
config_manager = ConfigManager()
