"""
OpenAPI 规范解析器。
"""

import json
import requests
from urllib.parse import urlparse
from typing import Dict, Any
from pathlib import Path

from ..core.interfaces import ParserStrategy
from ..core.models import OpenAPISpec
from ..exceptions import SwaggerParseError
from ..utils.cache import CachedParser


class OpenAPIParser(ParserStrategy):
    """OpenAPI 规范解析器。"""

    def __init__(self, timeout: int = 30):
        """
        初始化 OpenAPI 解析器。

        参数:
            timeout: URL 源的请求超时时间
        """
        self.timeout = timeout

    def parse(self, source: str) -> Dict[str, Any]:
        """
        从源解析 OpenAPI 规范。

        参数:
            source: OpenAPI 规范的文件路径或 URL

        返回:
            解析后的 OpenAPI 规范字典

        引发:
            SwaggerParseError: 如果解析失败
        """
        try:
            if self._is_url(source):
                data = self._parse_from_url(source)
            else:
                data = self._parse_from_file(source)

            # Validate the parsed specification
            if not self.validate(data):
                raise SwaggerParseError("Invalid OpenAPI specification", source=source)

            return data

        except Exception as e:
            if isinstance(e, SwaggerParseError):
                raise
            raise SwaggerParseError(f"Failed to parse OpenAPI spec: {str(e)}", source=source)

    def validate(self, spec: Dict[str, Any]) -> bool:
        """
        验证解析后的 OpenAPI 规范。

        参数:
            spec: 解析后的 OpenAPI 规范

        返回:
            如果有效返回 True，否则返回 False
        """
        try:
            # 使用 Pydantic 模型进行验证
            OpenAPISpec(**spec)
            return True
        except Exception:
            return False

    def _is_url(self, source: str) -> bool:
        """检查源是否为 URL。"""
        parsed = urlparse(source)
        return parsed.scheme in ('http', 'https')

    def _parse_from_url(self, url: str) -> Dict[str, Any]:
        """从 URL 解析 OpenAPI 规范。"""
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()

            # Try to detect content type
            content_type = response.headers.get('content-type', '').lower()

            if 'json' in content_type:
                return response.json()
            elif 'yaml' in content_type or 'yml' in content_type:
                import yaml
                return yaml.safe_load(response.text)
            else:
                # Try JSON first, then YAML
                try:
                    return response.json()
                except json.JSONDecodeError:
                    import yaml
                    return yaml.safe_load(response.text)

        except requests.RequestException as e:
            raise SwaggerParseError(f"Failed to fetch from URL {url}: {str(e)}")
        except (json.JSONDecodeError, yaml.YAMLError) as e:
            raise SwaggerParseError(f"Failed to parse content from URL {url}: {str(e)}")

    def _parse_from_file(self, file_path: str) -> Dict[str, Any]:
        """从文件解析 OpenAPI 规范。"""
        path = Path(file_path)

        if not path.exists():
            raise SwaggerParseError(f"File not found: {file_path}")

        if not path.is_file():
            raise SwaggerParseError(f"Path is not a file: {file_path}")

        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Try JSON first, then YAML
            try:
                return json.loads(content)
            except json.JSONDecodeError:
                import yaml
                try:
                    return yaml.safe_load(content)
                except yaml.YAMLError as e:
                    raise SwaggerParseError(f"Failed to parse file {file_path}: {str(e)}")

        except (IOError, OSError) as e:
            raise SwaggerParseError(f"Failed to read file {file_path}: {str(e)}")


class CachedOpenAPIParser(CachedParser):
    """支持缓存的 OpenAPI 解析器。"""

    def __init__(self, cache_dir: str = ".cache", **kwargs):
        """
        初始化带缓存的 OpenAPI 解析器。

        参数:
            cache_dir: 缓存目录
            **kwargs: OpenAPIParser 的参数
        """
        super().__init__(OpenAPIParser(**kwargs), cache_dir)
