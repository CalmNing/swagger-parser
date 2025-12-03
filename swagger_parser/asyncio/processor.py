"""
Asynchronous processing for OpenAPI parsing and generation.
"""

import asyncio
import aiohttp
import aiofiles
from pathlib import Path
from typing import Dict, Any, List, Optional, Union
from concurrent.futures import ThreadPoolExecutor
import json
import yaml

from ..core.models import GenerationConfig, GenerationResult
from ..parsers.openapi_parser import OpenAPIParser
from ..generators.model_generator import ModelGenerator
from ..generators.test_generator import TestGenerator
from ..exceptions import SwaggerParseError, GenerationError, NetworkError


class AsyncProcessor:
    """Asynchronous processor for OpenAPI operations."""

    def __init__(
        self,
        max_concurrent: int = 4,
        timeout: float = 30.0,
        session: Optional[aiohttp.ClientSession] = None
    ):
        """
        Initialize async processor.

        Args:
            max_concurrent: Maximum concurrent operations
            timeout: Request timeout in seconds
            session: Custom aiohttp session
        """
        self.max_concurrent = max_concurrent
        self.timeout = timeout
        self.session = session
        self._executor = ThreadPoolExecutor(max_workers=max_concurrent)

    async def __aenter__(self):
        """Async context manager entry."""
        if self.session is None:
            self.session = aiohttp.ClientSession(
                timeout=aiohttp.ClientTimeout(total=self.timeout)
            )
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        if self.session:
            await self.session.close()
        self._executor.shutdown(wait=True)

    async def parse_openapi_async(self, source: str) -> Dict[str, Any]:
        """
        Asynchronously parse OpenAPI specification.

        Args:
            source: File path or URL

        Returns:
            Parsed OpenAPI specification

        Raises:
            SwaggerParseError: If parsing fails
        """
        try:
            if self._is_url(source):
                return await self._parse_from_url_async(source)
            else:
                return await self._parse_from_file_async(source)
        except Exception as e:
            if isinstance(e, SwaggerParseError):
                raise
            raise SwaggerParseError(f"Failed to parse OpenAPI spec: {str(e)}", source=source)

    def _is_url(self, source: str) -> bool:
        """Check if source is a URL."""
        from urllib.parse import urlparse
        parsed = urlparse(source)
        return parsed.scheme in ('http', 'https')

    async def _parse_from_url_async(self, url: str) -> Dict[str, Any]:
        """Parse OpenAPI spec from URL asynchronously."""
        if not self.session:
            raise RuntimeError("HTTP session not available")

        try:
            async with self.session.get(url) as response:
                response.raise_for_status()

                content_type = response.headers.get('content-type', '').lower()
                text_content = await response.text()

                # Determine content type
                if 'json' in content_type:
                    return json.loads(text_content)
                elif 'yaml' in content_type or 'yml' in content_type:
                    import yaml
                    return yaml.safe_load(text_content)
                else:
                    # Try JSON first, then YAML
                    try:
                        return json.loads(text_content)
                    except json.JSONDecodeError:
                        import yaml
                        return yaml.safe_load(text_content)

        except aiohttp.ClientError as e:
            raise NetworkError(f"Failed to fetch from URL {url}: {str(e)}", url=url)
        except (json.JSONDecodeError, yaml.YAMLError) as e:
            raise SwaggerParseError(f"Failed to parse content from URL {url}: {str(e)}")

    async def _parse_from_file_async(self, file_path: str) -> Dict[str, Any]:
        """Parse OpenAPI spec from file asynchronously."""
        path = Path(file_path)

        if not path.exists():
            raise SwaggerParseError(f"File not found: {file_path}")

        if not path.is_file():
            raise SwaggerParseError(f"Path is not a file: {file_path}")

        try:
            async with aiofiles.open(path, 'r', encoding='utf-8') as f:
                content = await f.read()

            # Try JSON first, then YAML
            try:
                return json.loads(content)
            except json.JSONDecodeError:
                import yaml
                try:
                    return yaml.safe_load(content)
                except yaml.YAMLError as e:
                    raise SwaggerParseError(f"Failed to parse file {file_path}: {str(e)}")

        except (OSError, IOError) as e:
            raise SwaggerParseError(f"Failed to read file {file_path}: {str(e)}")

    async def generate_models_async(
        self,
        spec: Dict[str, Any],
        config: GenerationConfig
    ) -> str:
        """
        Generate Pydantic models asynchronously.

        Args:
            spec: Parsed OpenAPI specification
            config: Generation configuration

        Returns:
            Generated Python code
        """
        loop = asyncio.get_event_loop()
        generator = ModelGenerator()
        return await loop.run_in_executor(
            self._executor,
            lambda: generator.generate(spec, config)
        )

    async def generate_tests_async(
        self,
        spec: Dict[str, Any],
        config: GenerationConfig
    ) -> List[Dict[str, str]]:
        """
        Generate test cases asynchronously.

        Args:
            spec: Parsed OpenAPI specification
            config: Generation configuration

        Returns:
            List of test files
        """
        loop = asyncio.get_event_loop()
        generator = TestGenerator()
        return await loop.run_in_executor(
            self._executor,
            lambda: generator.generate_tests(spec, config)
        )

    async def generate_all_async(
        self,
        source: str,
        config: GenerationConfig
    ) -> GenerationResult:
        """
        Generate both models and tests asynchronously.

        Args:
            source: Input source
            config: Generation configuration

        Returns:
            Generation result
        """
        import time
        start_time = time.time()

        result = GenerationResult()

        try:
            # Parse specification
            spec = await self.parse_openapi_async(source)

            # Create output directory
            config.output_dir.mkdir(parents=True, exist_ok=True)

            # Generate models and tests concurrently
            model_task = None
            test_task = None

            if config.include_models:
                model_task = asyncio.create_task(
                    self.generate_models_async(spec, config)
                )

            if config.include_tests:
                test_task = asyncio.create_task(
                    self.generate_tests_async(spec, config)
                )

            # Wait for completion
            results = await asyncio.gather(
                model_task if model_task else asyncio.create_task(asyncio.sleep(0)),
                test_task if test_task else asyncio.create_task(asyncio.sleep(0)),
                return_exceptions=True
            )

            # Process results
            if config.include_models and results[0]:
                if isinstance(results[0], Exception):
                    result.add_error(f"Model generation failed: {str(results[0])}")
                else:
                    model_code = results[0]
                    output_path = ModelGenerator().get_output_path(config)
                    output_path.parent.mkdir(parents=True, exist_ok=True)
                    async with aiofiles.open(output_path, 'w', encoding='utf-8') as f:
                        await f.write(model_code)
                    result.add_file(output_path)

            if config.include_tests and results[1]:
                if isinstance(results[1], Exception):
                    result.add_error(f"Test generation failed: {str(results[1])}")
                else:
                    test_files = results[1]
                    output_dir = TestGenerator().get_output_path(config)
                    output_dir.mkdir(parents=True, exist_ok=True)

                    for test_file in test_files:
                        file_path = output_dir / test_file['filename']
                        async with aiofiles.open(file_path, 'w', encoding='utf-8') as f:
                            await f.write(test_file['content'])
                        result.add_file(file_path)

        except Exception as e:
            result.add_error(str(e))

        result.execution_time = time.time() - start_time
        return result


# Convenience functions
async def async_parse(source: str) -> Dict[str, Any]:
    """
    Convenience function for async parsing.

    Args:
        source: File path or URL

    Returns:
        Parsed OpenAPI specification
    """
    async with AsyncProcessor() as processor:
        return await processor.parse_openapi_async(source)


async def async_generate(
    source: str,
    config: GenerationConfig
) -> GenerationResult:
    """
    Convenience function for async generation.

    Args:
        source: Input source
        config: Generation configuration

    Returns:
        Generation result
    """
    async with AsyncProcessor() as processor:
        return await processor.generate_all_async(source, config)
