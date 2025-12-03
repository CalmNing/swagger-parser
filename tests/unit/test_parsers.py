"""
Unit tests for parsers.
"""

import pytest
import json
import yaml
from pathlib import Path
from unittest.mock import Mock, patch, AsyncMock

from swagger_parser.parsers.openapi_parser import OpenAPIParser, CachedOpenAPIParser
from swagger_parser.exceptions import SwaggerParseError, NetworkError


class TestOpenAPIParser:
    """Test OpenAPI parser functionality."""

    def test_parse_valid_json_file(self, tmp_path, sample_openapi_spec):
        """Test parsing a valid JSON file."""
        spec_file = tmp_path / "test_spec.json"
        with open(spec_file, 'w', encoding='utf-8') as f:
            json.dump(sample_openapi_spec, f)

        parser = OpenAPIParser()
        result = parser.parse(str(spec_file))

        assert result == sample_openapi_spec
        assert result["openapi"] == "3.0.0"
        assert "paths" in result
        assert "components" in result

    def test_parse_valid_yaml_file(self, tmp_path, sample_openapi_spec):
        """Test parsing a valid YAML file."""
        spec_file = tmp_path / "test_spec.yaml"
        with open(spec_file, 'w', encoding='utf-8') as f:
            yaml.dump(sample_openapi_spec, f)

        parser = OpenAPIParser()
        result = parser.parse(str(spec_file))

        assert result == sample_openapi_spec
        assert result["openapi"] == "3.0.0"

    def test_parse_invalid_json_file(self, tmp_path):
        """Test parsing an invalid JSON file."""
        spec_file = tmp_path / "invalid.json"
        with open(spec_file, 'w', encoding='utf-8') as f:
            f.write("invalid json content {")

        parser = OpenAPIParser()

        with pytest.raises(SwaggerParseError):
            parser.parse(str(spec_file))

    def test_parse_nonexistent_file(self):
        """Test parsing a nonexistent file."""
        parser = OpenAPIParser()

        with pytest.raises(SwaggerParseError, match="File not found"):
            parser.parse("/nonexistent/file.json")

    @patch('swagger_parser.parsers.openapi_parser.requests.get')
    def test_parse_valid_url(self, mock_get, sample_openapi_spec):
        """Test parsing from a valid URL."""
        mock_response = Mock()
        mock_response.json.return_value = sample_openapi_spec
        mock_response.headers = {"content-type": "application/json"}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        parser = OpenAPIParser()
        result = parser.parse("https://api.example.com/swagger.json")

        assert result == sample_openapi_spec
        mock_get.assert_called_once_with("https://api.example.com/swagger.json", timeout=30)

    @patch('swagger_parser.parsers.openapi_parser.requests.get')
    def test_parse_url_with_yaml_content(self, mock_get, sample_openapi_spec):
        """Test parsing YAML content from URL."""
        yaml_content = yaml.dump(sample_openapi_spec)

        mock_response = Mock()
        mock_response.text = yaml_content
        mock_response.headers = {"content-type": "application/yaml"}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        parser = OpenAPIParser()
        result = parser.parse("https://api.example.com/swagger.yaml")

        assert result == sample_openapi_spec

    @patch('swagger_parser.parsers.openapi_parser.requests.get')
    def test_parse_url_network_error(self, mock_get):
        """Test parsing from URL with network error."""
        mock_get.side_effect = Exception("Network error")

        parser = OpenAPIParser()

        with pytest.raises(SwaggerParseError):
            parser.parse("https://api.example.com/swagger.json")

    def test_validate_valid_spec(self, sample_openapi_spec):
        """Test validation of a valid spec."""
        parser = OpenAPIParser()
        assert parser.validate(sample_openapi_spec)

    def test_validate_invalid_spec(self):
        """Test validation of an invalid spec."""
        invalid_specs = [
            {},  # Empty dict
            {"invalid": "spec"},  # Missing required fields
            {"openapi": "2.0", "info": {}, "paths": {}},  # Wrong OpenAPI version
        ]

        parser = OpenAPIParser()
        for spec in invalid_specs:
            assert not parser.validate(spec)

    def test_is_url_detection(self):
        """Test URL detection."""
        parser = OpenAPIParser()

        assert parser._is_url("http://example.com")
        assert parser._is_url("https://example.com")
        assert not parser._is_url("/path/to/file.json")
        assert not parser._is_url("file.json")
        assert not parser._is_url("C:\\path\\to\\file.json")


class TestCachedOpenAPIParser:
    """Test cached OpenAPI parser functionality."""

    def test_cache_hit(self, tmp_path, sample_openapi_spec):
        """Test cache hit scenario."""
        spec_file = tmp_path / "test_spec.json"
        with open(spec_file, 'w', encoding='utf-8') as f:
            json.dump(sample_openapi_spec, f)

        parser = CachedOpenAPIParser(cache_dir=str(tmp_path / "cache"))
        result1 = parser.parse(str(spec_file))
        result2 = parser.parse(str(spec_file))  # Should use cache

        assert result1 == result2 == sample_openapi_spec

    def test_cache_with_custom_timeout(self, tmp_path, sample_openapi_spec):
        """Test cached parser with custom timeout."""
        spec_file = tmp_path / "test_spec.json"
        with open(spec_file, 'w', encoding='utf-8') as f:
            json.dump(sample_openapi_spec, f)

        parser = CachedOpenAPIParser(cache_dir=str(tmp_path / "cache"), timeout=60)
        result = parser.parse(str(spec_file))

        assert result == sample_openapi_spec
