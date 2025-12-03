"""
Configuration data models.
"""

from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field, validator


class DatabaseConfig(BaseModel):
    """Database configuration."""

    host: str = Field(default="localhost", description="Database host")
    port: int = Field(default=5432, description="Database port", ge=1, le=65535)
    name: str = Field(description="Database name")
    user: str = Field(description="Database user")
    password: str = Field(default="", description="Database password")

    @property
    def connection_string(self) -> str:
        """Get database connection string."""
        return f"postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.name}"

    @validator('port')
    def validate_port(cls, v):
        if not (1 <= v <= 65535):
            raise ValueError('Port must be between 1 and 65535')
        return v


class APIConfig(BaseModel):
    """API configuration."""

    base_url: str = Field(description="Base URL for API requests")
    timeout: int = Field(default=30, description="Request timeout in seconds", gt=0)
    headers: Dict[str, str] = Field(default_factory=dict, description="Default request headers")
    retries: int = Field(default=3, description="Number of retries for failed requests", ge=0, le=10)

    @validator('base_url')
    def validate_base_url(cls, v):
        if not v.startswith(('http://', 'https://')):
            raise ValueError('Base URL must start with http:// or https://')
        return v


class TemplateConfig(BaseModel):
    """Template configuration."""

    engine: str = Field(default="mustache", description="Template engine to use")
    cache_templates: bool = Field(default=True, description="Whether to cache compiled templates")
    template_dirs: List[str] = Field(default_factory=lambda: ["templates"], description="Template directories")

    @validator('engine')
    def validate_engine(cls, v):
        valid_engines = ['mustache', 'jinja2', 'django']
        if v not in valid_engines:
            raise ValueError(f'Engine must be one of: {valid_engines}')
        return v


class LoggingConfig(BaseModel):
    """Logging configuration."""

    level: str = Field(default="INFO", description="Logging level")
    format: str = Field(default="json", description="Log format ('json' or 'console')")
    file_path: Optional[str] = Field(default=None, description="Log file path")

    @validator('level')
    def validate_level(cls, v):
        valid_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
        if v.upper() not in valid_levels:
            raise ValueError(f'Log level must be one of: {valid_levels}')
        return v.upper()

    @validator('format')
    def validate_format(cls, v):
        valid_formats = ['json', 'console']
        if v not in valid_formats:
            raise ValueError(f'Log format must be one of: {valid_formats}')
        return v


class GenerationConfig(BaseModel):
    """Code generation configuration."""

    input_source: str = Field(description="Input source (file path or URL)")
    output_dir: str = Field(default="generated", description="Output directory")
    target: str = Field(default="both", description="Generation target")

    # Model generation options
    models_output_file: str = Field(default="models/schema_models.py", description="Models output file")
    include_models: bool = Field(default=True, description="Generate models")

    # Test generation options
    tests_output_dir: str = Field(default="testcase", description="Tests output directory")
    include_tests: bool = Field(default=True, description="Generate tests")

    # Code generation options
    generate_json: bool = Field(default=False, description="Generate intermediate JSON")
    validate_input: bool = Field(default=True, description="Validate input specification")

    @validator('target')
    def validate_target(cls, v):
        valid_targets = ['models', 'tests', 'both']
        if v not in valid_targets:
            raise ValueError(f'Target must be one of: {valid_targets}')
        return v


class AppConfig(BaseModel):
    """Main application configuration."""

    database: DatabaseConfig = Field(default_factory=DatabaseConfig, description="Database configuration")
    api: APIConfig = Field(description="API configuration")
    template: TemplateConfig = Field(default_factory=TemplateConfig, description="Template configuration")
    logging: LoggingConfig = Field(default_factory=LoggingConfig, description="Logging configuration")
    generation: GenerationConfig = Field(default_factory=GenerationConfig, description="Generation configuration")

    class Config:
        validate_assignment = True
        json_encoders = {
            # Custom JSON encoders if needed
        }

    def to_dict(self) -> Dict[str, Any]:
        """Convert config to dictionary."""
        return self.dict()

    def to_yaml(self) -> str:
        """Convert config to YAML string."""
        import yaml
        return yaml.dump(self.dict(), default_flow_style=False, indent=2)

    def to_json(self, indent: int = 2) -> str:
        """Convert config to JSON string."""
        return self.json(indent=indent)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'AppConfig':
        """Create config from dictionary."""
        return cls(**data)

    @classmethod
    def from_yaml(cls, yaml_str: str) -> 'AppConfig':
        """Create config from YAML string."""
        import yaml
        data = yaml.safe_load(yaml_str)
        return cls.from_dict(data)

    @classmethod
    def from_json(cls, json_str: str) -> 'AppConfig':
        """Create config from JSON string."""
        return cls.parse_raw(json_str)
