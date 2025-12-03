"""
Unit tests for generators.
"""

import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock

from swagger_parser.generators.model_generator import ModelGenerator
from swagger_parser.generators.test_generator import TestGenerator
from swagger_parser.core.models import GenerationConfig
from swagger_parser.exceptions import GenerationError


class TestModelGenerator:
    """Test model generator functionality."""

    def test_generate_with_valid_spec(self, tmp_path, sample_openapi_spec):
        """Test model generation with valid spec."""
        config = GenerationConfig(
            input_source="test.json",
            output_dir=tmp_path,
            models_output_file="models.py"
        )

        generator = ModelGenerator()
        result = generator.generate(sample_openapi_spec, config)

        # Check that the result contains expected content
        assert "class User" in result
        assert "class UserCreate" in result
        assert "id : int" in result
        assert "name : str" in result
        assert "email : str" in result

    def test_generate_with_complex_spec(self, tmp_path):
        """Test model generation with complex spec."""
        complex_spec = {
            "components": {
                "schemas": {
                    "ComplexModel": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "integer"},
                            "metadata": {
                                "type": "object",
                                "properties": {
                                    "tags": {"type": "array", "items": {"type": "string"}},
                                    "count": {"type": "integer"}
                                }
                            },
                            "references": {
                                "type": "array",
                                "items": {"$ref": "#/components/schemas/Reference"}
                            }
                        },
                        "required": ["id"]
                    },
                    "Reference": {
                        "type": "object",
                        "properties": {
                            "url": {"type": "string"},
                            "type": {"type": "string"}
                        }
                    }
                }
            }
        }

        config = GenerationConfig(
            input_source="test.json",
            output_dir=tmp_path,
            models_output_file="models.py"
        )

        generator = ModelGenerator()
        result = generator.generate(complex_spec, config)

        # Check that complex types are handled
        assert "class ComplexModel" in result
        assert "class Reference" in result
        assert "List[str]" in result
        assert "List[Reference]" in result

    def test_generate_without_schemas(self):
        """Test model generation without schemas."""
        spec = {"components": {}}

        config = GenerationConfig(
            input_source="test.json",
            output_dir=Path("test"),
            models_output_file="models.py"
        )

        generator = ModelGenerator()

        with pytest.raises(GenerationError, match="No schemas found"):
            generator.generate(spec, config)

    def test_get_output_path(self, tmp_path):
        """Test output path generation."""
        config = GenerationConfig(
            input_source="test.json",
            output_dir=tmp_path,
            models_output_file="custom/models.py"
        )

        generator = ModelGenerator()
        output_path = generator.get_output_path(config)

        expected = tmp_path / "custom" / "models.py"
        assert output_path == expected


class TestTestGenerator:
    """Test test generator functionality."""

    def test_generate_tests_with_valid_spec(self, tmp_path, sample_openapi_spec):
        """Test test generation with valid spec."""
        config = GenerationConfig(
            input_source="test.json",
            output_dir=tmp_path,
            tests_output_dir="tests"
        )

        generator = TestGenerator()
        test_files = generator.generate_tests(sample_openapi_spec, config)

        assert len(test_files) > 0
        assert "filename" in test_files[0]
        assert "content" in test_files[0]
        assert "test_" in test_files[0]["filename"]
        assert "getUsers" in test_files[0]["content"]

    def test_generate_tests_without_paths(self):
        """Test test generation without paths."""
        spec = {"components": {"schemas": {}}}

        config = GenerationConfig(
            input_source="test.json",
            output_dir=Path("test"),
            tests_output_dir="tests"
        )

        generator = TestGenerator()

        with pytest.raises(GenerationError, match="No paths found"):
            generator.generate_tests(spec, config)

    def test_generate_tests_with_parameters(self, tmp_path):
        """Test test generation with various parameter types."""
        spec_with_params = {
            "paths": {
                "/api/test/{id}": {
                    "get": {
                        "operationId": "testOperation",
                        "tags": ["test"],
                        "parameters": [
                            {
                                "name": "id",
                                "in": "path",
                                "required": True,
                                "schema": {"type": "integer"}
                            },
                            {
                                "name": "filter",
                                "in": "query",
                                "schema": {"type": "string"}
                            },
                            {
                                "name": "Authorization",
                                "in": "header",
                                "schema": {"type": "string"}
                            }
                        ],
                        "responses": {"200": {"description": "Success"}}
                    }
                }
            },
            "components": {"schemas": {}}
        }

        config = GenerationConfig(
            input_source="test.json",
            output_dir=tmp_path,
            tests_output_dir="tests"
        )

        generator = TestGenerator()
        test_files = generator.generate_tests(spec_with_params, config)

        assert len(test_files) == 1
        content = test_files[0]["content"]

        # Check for parameter handling
        assert "pathParams" in content or "params[" in content
        assert "headers[" in content

    def test_get_output_path(self, tmp_path):
        """Test output directory path generation."""
        config = GenerationConfig(
            input_source="test.json",
            output_dir=tmp_path,
            tests_output_dir="custom_tests"
        )

        generator = TestGenerator()
        output_path = generator.get_output_path(config)

        expected = tmp_path / "custom_tests"
        assert output_path == expected

    def test_to_pinyin_filename(self):
        """Test Chinese to pinyin filename conversion."""
        generator = TestGenerator()

        # Test Chinese conversion (mock the pypinyin behavior)
        with patch('swagger_parser.generators.test_generator.lazy_pinyin') as mock_pinyin:
            mock_pinyin.return_value = ['gong', 'zuo', 'tai']
            result = generator._to_pinyin_filename("工作台")
            assert result == "gongzuotai"

    def test_to_pinyin_filename_fallback(self):
        """Test pinyin conversion fallback."""
        generator = TestGenerator()

        # Test fallback when pinyin fails
        with patch('swagger_parser.generators.test_generator.lazy_pinyin') as mock_pinyin:
            mock_pinyin.side_effect = Exception("Pinyin conversion failed")
            result = generator._to_pinyin_filename("工作台")
            assert result == "工作台".lower().replace(' ', '_')

    def test_to_camel_case(self):
        """Test camel case conversion."""
        generator = TestGenerator()

        with patch('swagger_parser.generators.test_generator.lazy_pinyin') as mock_pinyin:
            mock_pinyin.return_value = ['gong', 'zuo', 'tai']
            result = generator._to_camel_case("工作台")
            assert result == "GongZuoTai"

    def test_get_model_imports(self, sample_openapi_spec):
        """Test model import generation."""
        generator = TestGenerator()

        # Mock API data with model references
        apis = [
            {
                "bodyRef": "UserCreate",
                "queryParams": [],
                "pathParams": []
            },
            {
                "bodyRef": None,
                "queryParams": [{"schema": {"$ref": "#/components/schemas/User"}}],
                "pathParams": []
            }
        ]

        imports = generator._get_model_imports(apis)
        assert "UserCreate" in imports
        assert "User" in imports
