"""
Pytest 配置和共享夹具。
"""

import pytest
import json
import yaml
from pathlib import Path
from typing import Dict, Any, Generator as GenType
import tempfile
import shutil

from swagger_parser.core import Generator, GenerationConfig
from swagger_parser.config.manager import config_manager
from swagger_parser.config.models import AppConfig


@pytest.fixture(scope="session")
def sample_openapi_spec() -> Dict[str, Any]:
    """加载用于测试的示例 OpenAPI 规范。"""
    fixture_path = Path(__file__).parent / "fixtures" / "sample_openapi.json"
    if fixture_path.exists():
        with open(fixture_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    # Fallback to a minimal spec
    return {
        "openapi": "3.0.0",
        "info": {
            "title": "Test API",
            "version": "1.0.0",
            "description": "Test API for unit tests"
        },
        "servers": [
            {"url": "https://api.test.com/v1"}
        ],
        "paths": {
            "/users": {
                "get": {
                    "summary": "Get all users",
                    "operationId": "getUsers",
                    "tags": ["users"],
                    "parameters": [
                        {
                            "name": "limit",
                            "in": "query",
                            "schema": {"type": "integer", "default": 10}
                        }
                    ],
                    "responses": {
                        "200": {
                            "description": "Success",
                            "content": {
                                "application/json": {
                                    "schema": {
                                        "type": "array",
                                        "items": {"$ref": "#/components/schemas/User"}
                                    }
                                }
                            }
                        }
                    }
                },
                "post": {
                    "summary": "Create user",
                    "operationId": "createUser",
                    "tags": ["users"],
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {"$ref": "#/components/schemas/UserCreate"}
                            }
                        }
                    },
                    "responses": {
                        "201": {
                            "description": "Created",
                            "content": {
                                "application/json": {
                                    "schema": {"$ref": "#/components/schemas/User"}
                                }
                            }
                        }
                    }
                }
            },
            "/users/{id}": {
                "get": {
                    "summary": "Get user by ID",
                    "operationId": "getUserById",
                    "tags": ["users"],
                    "parameters": [
                        {
                            "name": "id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "integer"}
                        }
                    ],
                    "responses": {
                        "200": {
                            "description": "Success",
                            "content": {
                                "application/json": {
                                    "schema": {"$ref": "#/components/schemas/User"}
                                }
                            }
                        }
                    }
                }
            }
        },
        "components": {
            "schemas": {
                "User": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer", "description": "User ID"},
                        "name": {"type": "string", "description": "User name"},
                        "email": {"type": "string", "format": "email", "description": "User email"},
                        "created_at": {"type": "string", "format": "date-time", "description": "Creation time"}
                    },
                    "required": ["id", "name", "email"]
                },
                "UserCreate": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string", "description": "User name"},
                        "email": {"type": "string", "format": "email", "description": "User email"}
                    },
                    "required": ["name", "email"]
                }
            }
        }
    }


@pytest.fixture
def generator() -> Generator:
    """Create a generator instance for testing."""
    return Generator()


@pytest.fixture
def temp_output_dir(tmp_path: Path) -> Path:
    """Create a temporary output directory."""
    output_dir = tmp_path / "generated"
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


@pytest.fixture
def config(temp_output_dir: Path) -> GenerationConfig:
    """Create a test configuration."""
    return GenerationConfig(
        input_source="test.json",
        output_dir=temp_output_dir,
        target="both",
        include_models=True,
        include_tests=True
    )


@pytest.fixture
def sample_openapi_file(tmp_path: Path, sample_openapi_spec: Dict[str, Any]) -> Path:
    """Create a temporary OpenAPI spec file."""
    spec_file = tmp_path / "test_spec.json"
    with open(spec_file, 'w', encoding='utf-8') as f:
        json.dump(sample_openapi_spec, f, indent=2)
    return spec_file


@pytest.fixture
def sample_config_file(tmp_path: Path) -> Path:
    """Create a sample configuration file."""
    config_data = {
        "api": {
            "base_url": "https://api.test.com",
            "timeout": 30
        },
        "template": {
            "engine": "mustache"
        }
    }

    config_file = tmp_path / "test_config.yaml"
    with open(config_file, 'w', encoding='utf-8') as f:
        yaml.dump(config_data, f)

    return config_file


@pytest.fixture
def mock_env_vars(monkeypatch):
    """Mock environment variables for testing."""
    env_vars = {
        "SWAGGER_API_BASE_URL": "https://test.example.com",
        "SWAGGER_API_TIMEOUT": "60",
        "SWAGGER_TEMPLATE_ENGINE": "jinja2",
        "SWAGGER_LOG_LEVEL": "DEBUG"
    }

    for key, value in env_vars.items():
        monkeypatch.setenv(key, value)

    return env_vars


@pytest.fixture
def isolated_config():
    """Create isolated configuration for testing."""
    # This would reset any global config state
    # For now, just return a marker
    return "isolated_config"


@pytest.fixture(scope="session", autouse=True)
def setup_test_environment():
    """Setup test environment variables and configuration."""
    # Set test-specific environment variables
    import os
    os.environ.setdefault("SWAGGER_API_BASE_URL", "https://test.example.com")
    os.environ.setdefault("SWAGGER_LOG_LEVEL", "WARNING")  # Reduce log noise in tests


@pytest.fixture
def performance_monitor():
    """Get performance monitor for testing."""
    from swagger_parser.logging import performance_monitor
    # Clear any existing metrics
    performance_monitor.clear_metrics()
    return performance_monitor
