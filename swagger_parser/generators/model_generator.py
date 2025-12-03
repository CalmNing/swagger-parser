"""
从 OpenAPI 规范生成 Pydantic 模型的生成器。
"""

import json
from pathlib import Path
from typing import Dict, Any, List

from ..core.interfaces import GeneratorStrategy
from ..core.models import GenerationConfig, GenerationResult
from ..exceptions import GenerationError
from ..utils.sorting import sorted_class
from ..utils.schema_processor import process_schemas


class ModelGenerator(GeneratorStrategy):
    """Pydantic 模型生成器。"""

    def generate(self, spec: Dict[str, Any], config: GenerationConfig) -> str:
        """
        从 OpenAPI 规范生成 Pydantic 模型。

        参数:
            spec: 解析后的 OpenAPI 规范
            config: 生成配置

        返回:
            生成的 Python 代码字符串

        引发:
            GenerationError: 如果生成失败
        """
        try:
            # Extract schemas from the specification
            schemas = spec.get("components", {}).get("schemas", {})

            if not schemas:
                raise GenerationError("No schemas found in OpenAPI specification")

            # Process schemas into internal representation
            result = process_schemas(schemas)

            # Sort classes by dependencies
            result = sorted_class(result)

            # Generate Python code from templates
            template_path = config.template_dir / "model_template.mustache"
            if not template_path.exists():
                raise GenerationError(f"Template not found: {template_path}")

            with open(template_path, 'r', encoding='utf-8') as f:
                template_content = f.read()

            # Use mustache template engine (for now)
            import pystache
            rendered = pystache.render(template_content, result)

            return rendered

        except Exception as e:
            raise GenerationError(f"Failed to generate models: {str(e)}")

    def get_output_path(self, config: GenerationConfig) -> Path:
        """
        获取生成模型的输出路径。

        参数:
            config: 生成配置

        返回:
            生成文件应写入的路径
        """
        return config.output_dir / config.models_output_file
