"""
Core interfaces and abstract base classes for the swagger parser.
"""

from .interfaces import ParserStrategy, GeneratorStrategy
from .models import OpenAPISpec, GenerationResult, GenerationConfig
from .parser import Parser, Generator

__all__ = [
    "ParserStrategy",
    "GeneratorStrategy",
    "OpenAPISpec",
    "GenerationResult",
    "GenerationConfig",
    "Parser",
    "Generator"
]
