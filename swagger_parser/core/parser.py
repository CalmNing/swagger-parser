"""
Main parser class that orchestrates the parsing and generation process.
"""

import time
from pathlib import Path
from typing import Optional, List

from .models import GenerationConfig, GenerationResult
from .interfaces import ParserStrategy, GeneratorStrategy
from ..parsers.openapi_parser import OpenAPIParser
from ..generators.model_generator import ModelGenerator
from ..generators.test_generator import TestGenerator
from ..config.manager import config_manager
from ..exceptions import SwaggerParseError, GenerationError


class Parser:
    """Main parser class for OpenAPI specifications."""

    def __init__(
        self,
        parser: Optional[ParserStrategy] = None,
        config_file: Optional[str] = None,
        env_file: Optional[str] = None
    ):
        """
        Initialize the parser.

        Args:
            parser: Custom parser strategy (optional)
            config_file: Configuration file path (optional)
            env_file: Environment file path (optional)
        """
        self.parser = parser or OpenAPIParser()
        self.config_manager = config_manager
        if config_file:
            self.config_manager = type(config_manager)(config_file, env_file)

    def parse_and_generate(self, config: GenerationConfig) -> GenerationResult:
        """
        Parse OpenAPI specification and generate code.

        Args:
            config: Generation configuration

        Returns:
            Generation result
        """
        start_time = time.time()

        result = GenerationResult()

        try:
            # Parse the specification
            spec = self.parser.parse(config.input_source)

            # Create output directory
            config.output_dir.mkdir(parents=True, exist_ok=True)

            # Generate models if requested
            if config.include_models:
                self._generate_models(spec, config, result)

            # Generate tests if requested
            if config.include_tests:
                self._generate_tests(spec, config, result)

            result.execution_time = time.time() - start_time

        except (SwaggerParseError, GenerationError) as e:
            result.add_error(str(e))
            result.execution_time = time.time() - start_time

        return result

    def _generate_models(self, spec: dict, config: GenerationConfig, result: GenerationResult):
        """Generate Pydantic models."""
        try:
            generator = ModelGenerator()
            code = generator.generate(spec, config)

            output_path = generator.get_output_path(config)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(code)

            result.add_file(output_path)

        except Exception as e:
            result.add_error(f"Model generation failed: {str(e)}")

    def _generate_tests(self, spec: dict, config: GenerationConfig, result: GenerationResult):
        """Generate API test cases."""
        try:
            generator = TestGenerator()
            test_files = generator.generate_tests(spec, config)

            output_dir = generator.get_output_path(config)
            output_dir.mkdir(parents=True, exist_ok=True)

            for test_file in test_files:
                file_path = output_dir / test_file['filename']
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(test_file['content'])

                result.add_file(file_path)

        except Exception as e:
            result.add_error(f"Test generation failed: {str(e)}")


class Generator:
    """Code generator facade class."""

    def __init__(self, config_file: Optional[str] = None, env_file: Optional[str] = None):
        """
        Initialize the generator.

        Args:
            config_file: Configuration file path (optional)
            env_file: Environment file path (optional)
        """
        self.config_manager = config_manager
        if config_file:
            self.config_manager = type(config_manager)(config_file, env_file)

    def generate_models(
        self,
        input_source: str,
        output_path: str = "models/schema_models.py",
        json_output: Optional[str] = None
    ) -> GenerationResult:
        """
        Generate Pydantic models from OpenAPI specification.

        Args:
            input_source: Input source (file path or URL)
            output_path: Output path for generated models
            json_output: Optional JSON output path

        Returns:
            Generation result
        """
        config = GenerationConfig(
            input_source=input_source,
            target="models",
            models_output_file=output_path,
            generate_json=json_output is not None
        )

        if json_output:
            config.output_json_path = json_output

        parser = Parser()
        return parser.parse_and_generate(config)

    def generate_tests(
        self,
        input_source: str,
        output_dir: str = "testcase"
    ) -> GenerationResult:
        """
        Generate API test cases from OpenAPI specification.

        Args:
            input_source: Input source (file path or URL)
            output_dir: Output directory for test files

        Returns:
            Generation result
        """
        config = GenerationConfig(
            input_source=input_source,
            target="tests",
            tests_output_dir=output_dir
        )

        parser = Parser()
        return parser.parse_and_generate(config)

    def generate_all(
        self,
        input_source: str,
        output_dir: str = "generated",
        models_path: str = "models/schema_models.py",
        tests_dir: str = "testcase"
    ) -> GenerationResult:
        """
        Generate both models and tests.

        Args:
            input_source: Input source (file path or URL)
            output_dir: Base output directory
            models_path: Models output path (relative to output_dir)
            tests_dir: Tests output directory (relative to output_dir)

        Returns:
            Generation result
        """
        output_path = Path(output_dir)

        config = GenerationConfig(
            input_source=input_source,
            output_dir=output_path,
            target="both",
            models_output_file=models_path,
            tests_output_dir=tests_dir
        )

        parser = Parser()
        return parser.parse_and_generate(config)
