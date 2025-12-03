"""
Plugin system for extensible generators and parsers.
"""

from .registry import PluginRegistry, plugin_registry
from .template_engines import (
    TemplateEngine,
    MustacheEngine,
    Jinja2Engine,
    DjangoEngine,
    TemplateManager,
    template_manager
)

__all__ = [
    "PluginRegistry",
    "plugin_registry",
    "TemplateEngine",
    "MustacheEngine",
    "Jinja2Engine",
    "DjangoEngine",
    "TemplateManager",
    "template_manager"
]
