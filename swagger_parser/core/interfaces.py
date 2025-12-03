"""
解析器和生成器的核心接口。
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Protocol
from pathlib import Path


class ParserStrategy(ABC):
    """OpenAPI 规范解析器的抽象基类。"""

    @abstractmethod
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
        pass

    @abstractmethod
    def validate(self, spec: Dict[str, Any]) -> bool:
        """
        验证解析后的 OpenAPI 规范。

        参数:
            spec: 解析后的 OpenAPI 规范

        返回:
            如果有效返回 True，否则返回 False
        """
        pass


class GeneratorStrategy(ABC):
    """代码生成器的抽象基类。"""

    @abstractmethod
    def generate(self, spec: Dict[str, Any], config: 'GenerationConfig') -> str:
        """
        从 OpenAPI 规范生成代码。

        参数:
            spec: 解析后的 OpenAPI 规范
            config: 生成配置

        返回:
            生成的代码字符串

        引发:
            GenerationError: 如果生成失败
        """
        pass

    @abstractmethod
    def get_output_path(self, config: 'GenerationConfig') -> Path:
        """
        获取生成文件的输出路径。

        参数:
            config: 生成配置

        返回:
            生成文件应写入的路径
        """
        pass


class TemplateEngine(Protocol):
    """模板引擎的协议。"""

    def render(self, template: str, context: Dict[str, Any]) -> str:
        """
        使用给定上下文渲染模板。

        参数:
            template: 模板字符串
            context: 用于模板渲染的上下文字典

        返回:
            渲染后的模板字符串
        """
        pass
