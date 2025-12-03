"""
用于管理生成器和模板引擎的插件注册器。
"""

from typing import Dict, Type, Any
from ..core.interfaces import ParserStrategy, GeneratorStrategy, TemplateEngine


class PluginRegistry:
    """用于管理插件的注册器。"""

    def __init__(self):
        self.parsers: Dict[str, Type[ParserStrategy]] = {}
        self.generators: Dict[str, Type[GeneratorStrategy]] = {}
        self.template_engines: Dict[str, TemplateEngine] = {}

    def register_parser(self, name: str, parser_class: Type[ParserStrategy]):
        """
        Register a parser.

        Args:
            name: Parser name
            parser_class: Parser class
        """
        self.parsers[name] = parser_class

    def register_generator(self, name: str, generator_class: Type[GeneratorStrategy]):
        """
        Register a generator.

        Args:
            name: Generator name
            generator_class: Generator class
        """
        self.generators[name] = generator_class

    def register_template_engine(self, name: str, engine: TemplateEngine):
        """
        Register a template engine.

        Args:
            name: Engine name
            engine: Template engine instance
        """
        self.template_engines[name] = engine

    def get_parser(self, name: str) -> Type[ParserStrategy]:
        """
        Get a registered parser.

        Args:
            name: Parser name

        Returns:
            Parser class

        Raises:
            KeyError: If parser is not registered
        """
        return self.parsers[name]

    def get_generator(self, name: str) -> Type[GeneratorStrategy]:
        """
        Get a registered generator.

        Args:
            name: Generator name

        Returns:
            Generator class

        Raises:
            KeyError: If generator is not registered
        """
        return self.generators[name]

    def get_template_engine(self, name: str) -> TemplateEngine:
        """
        Get a registered template engine.

        Args:
            name: Engine name

        Returns:
            Template engine instance

        Raises:
            KeyError: If engine is not registered
        """
        return self.template_engines[name]

    def list_parsers(self) -> list[str]:
        """List all registered parsers."""
        return list(self.parsers.keys())

    def list_generators(self) -> list[str]:
        """List all registered generators."""
        return list(self.generators.keys())

    def list_template_engines(self) -> list[str]:
        """List all registered template engines."""
        return list(self.template_engines.keys())

    def unregister_parser(self, name: str):
        """
        Unregister a parser.

        Args:
            name: Parser name
        """
        self.parsers.pop(name, None)

    def unregister_generator(self, name: str):
        """
        Unregister a generator.

        Args:
            name: Generator name
        """
        self.generators.pop(name, None)

    def unregister_template_engine(self, name: str):
        """
        Unregister a template engine.

        Args:
            name: Engine name
        """
        self.template_engines.pop(name, None)

    def clear_all(self):
        """Clear all registered plugins."""
        self.parsers.clear()
        self.generators.clear()
        self.template_engines.clear()

    def is_parser_registered(self, name: str) -> bool:
        """Check if a parser is registered."""
        return name in self.parsers

    def is_generator_registered(self, name: str) -> bool:
        """Check if a generator is registered."""
        return name in self.generators

    def is_template_engine_registered(self, name: str) -> bool:
        """Check if a template engine is registered."""
        return name in self.template_engines

    def get_registered_plugins_info(self) -> Dict[str, Any]:
        """Get information about all registered plugins."""
        return {
            "parsers": list(self.parsers.keys()),
            "generators": list(self.generators.keys()),
            "template_engines": list(self.template_engines.keys()),
            "total_parsers": len(self.parsers),
            "total_generators": len(self.generators),
            "total_template_engines": len(self.template_engines),
            "total_plugins": len(self.parsers) + len(self.generators) + len(self.template_engines)
        }


# Global plugin registry
plugin_registry = PluginRegistry()
