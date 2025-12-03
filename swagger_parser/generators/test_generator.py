"""
从 OpenAPI 规范生成 API 测试用例的生成器。
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, List
from pypinyin import lazy_pinyin, Style

from ..core.interfaces import GeneratorStrategy
from ..core.models import GenerationConfig, GenerationResult
from ..exceptions import GenerationError
from ..utils.api_processor import process_apis


class TestGenerator(GeneratorStrategy):
    """API 测试用例生成器。"""

    def generate(self, spec: Dict[str, Any], config: GenerationConfig) -> str:
        """
        从 OpenAPI 规范生成 API 测试用例。

        此方法不用于测试生成，因为它生成多个文件。
        请改用 generate_tests 方法。

        参数:
            spec: 解析后的 OpenAPI 规范
            config: 生成配置

        引发:
            NotImplementedError: 此方法不支持测试生成
        """
        raise NotImplementedError("请使用 generate_tests 方法进行测试生成")

    def generate_tests(self, spec: Dict[str, Any], config: GenerationConfig) -> List[Dict[str, str]]:
        """
        从 OpenAPI 规范生成 API 测试用例。

        参数:
            spec: 解析后的 OpenAPI 规范
            config: 生成配置

        返回:
            包含每个测试文件的文件名和内容的字典列表

        引发:
            GenerationError: 如果生成失败
        """
        try:
            # Extract paths and schemas
            paths = spec.get("paths", {})
            schemas = spec.get("components", {}).get("schemas", {})
            tags = spec.get("tags", [])

            if not paths:
                raise GenerationError("No paths found in OpenAPI specification")

            # Process APIs grouped by tags
            apis_by_tag = process_apis(paths, schemas, tags)

            # Generate test files for each tag
            test_files = []
            template_path = config.template_dir / "api_test_template.mustache"

            if not template_path.exists():
                raise GenerationError(f"Template not found: {template_path}")

            with open(template_path, 'r', encoding='utf-8') as f:
                template_content = f.read()

            # Generate test file for each tag
            for tag_name, apis in apis_by_tag.items():
                # Convert Chinese tag name to pinyin for filename
                filename = f"test_{self._to_pinyin_filename(tag_name)}.py"

                # Prepare context for template
                context = {
                    "class_name": self._to_camel_case(tag_name) + "Test",
                    "tag_name": tag_name,
                    "apis": apis,
                    "model_imports": self._get_model_imports(apis)
                }

                # Render template
                import pystache
                rendered = pystache.render(template_content, context)

                test_files.append({
                    "filename": filename,
                    "content": rendered
                })

            return test_files

        except Exception as e:
            raise GenerationError(f"Failed to generate tests: {str(e)}")

    def get_output_path(self, config: GenerationConfig) -> Path:
        """
        获取生成测试的输出目录。

        参数:
            config: 生成配置

        返回:
            生成的测试文件应写入的路径
        """
        return config.output_dir / config.tests_output_dir

    def _to_pinyin_filename(self, text: str) -> str:
        """Convert Chinese text to pinyin for filename."""
        try:
            # Try to convert to pinyin
            pinyin_list = lazy_pinyin(text, style=Style.NORMAL)
            filename = ''.join(pinyin_list)
        except Exception:
            # Fallback to original text if pinyin conversion fails
            filename = text.lower()

        # Sanitize filename - remove/replace invalid characters
        import re
        # Replace common problematic characters
        filename = filename.replace(' ', '_').replace('-', '_').replace('，', '_').replace('\\', '_').replace('/', '_')
        filename = filename.replace('(', '').replace(')', '').replace('【', '').replace('】', '')
        filename = filename.replace('。', '').replace('，', '').replace('！', '').replace('？', '')

        # Remove any remaining non-alphanumeric characters except underscore
        filename = re.sub(r'[^a-zA-Z0-9_]', '', filename)

        # Ensure it starts with a letter
        if filename and not filename[0].isalpha():
            filename = 'tag_' + filename

        return filename

    def _to_camel_case(self, text: str) -> str:
        """Convert text to CamelCase."""
        try:
            pinyin_list = lazy_pinyin(text, style=Style.NORMAL)
            return ''.join(word.capitalize() for word in pinyin_list)
        except Exception:
            # Fallback to simple camel case
            words = text.replace('_', ' ').replace('-', ' ').split()
            return ''.join(word.capitalize() for word in words)

    def _get_model_imports(self, apis: List[Dict[str, Any]]) -> List[str]:
        """Get unique model imports needed for the test file."""
        imports = set()

        for api in apis:
            # Check for models in request bodies
            if api.get('bodyRef'):
                imports.add(api['bodyRef'])

            # Check for models in parameters
            for param in api.get('queryParams', []):
                if param.get('schema', {}).get('$ref'):
                    ref = param['schema']['$ref'].split('/')[-1]
                    imports.add(ref)

            for param in api.get('pathParams', []):
                if param.get('schema', {}).get('$ref'):
                    ref = param['schema']['$ref'].split('/')[-1]
                    imports.add(ref)

        return sorted(list(imports))
