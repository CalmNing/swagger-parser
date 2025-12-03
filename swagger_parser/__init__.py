"""
Swagger/OpenAPI 解析器和代码生成器

一个功能全面的工具，用于解析 OpenAPI 规范并生成具有高度可配置性和可扩展性的
Python 模型和测试用例。
"""

__version__ = "2.0.0"
__author__ = "Architecture Team"

from .core import Parser, Generator, GenerationResult

__all__ = [
    "Parser",
    "Generator",
    "GenerationResult"
]
