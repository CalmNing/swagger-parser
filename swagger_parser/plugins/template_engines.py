"""
Template engine implementations.
"""

from typing import Dict, Any, Optional, Union
from pathlib import Path
import os
from abc import ABC, abstractmethod

from ..exceptions import TemplateError


class TemplateEngine(ABC):
    """Abstract base class for template engines."""

    def __init__(self, **kwargs):
        self.options = kwargs

    @abstractmethod
    def render(self, template: str, context: Dict[str, Any]) -> str:
        """Render template with context."""
        pass

    @abstractmethod
    def render_file(self, template_path: Union[str, Path], context: Dict[str, Any]) -> str:
        """Render template from file."""
        pass

    def validate_template(self, template: str) -> bool:
        """Validate template syntax."""
        try:
            self.render(template, {})
            return True
        except Exception:
            return False


class MustacheEngine(TemplateEngine):
    """Mustache template engine."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        try:
            import pystache
            self.engine = pystache
        except ImportError:
            raise ImportError("pystache is required for MustacheEngine")

    def render(self, template: str, context: Dict[str, Any]) -> str:
        return self.engine.render(template, context)

    def render_file(self, template_path: Union[str, Path], context: Dict[str, Any]) -> str:
        path = Path(template_path)
        if not path.exists():
            raise TemplateError(f"Template file not found: {template_path}")

        with open(path, 'r', encoding='utf-8') as f:
            template = f.read()

        return self.render(template, context)


class Jinja2Engine(TemplateEngine):
    """Jinja2 template engine."""

    def __init__(self, template_dir: Optional[str] = None, **kwargs):
        super().__init__(**kwargs)
        try:
            import jinja2
            self.env = jinja2.Environment(
                loader=jinja2.FileSystemLoader(template_dir) if template_dir else None,
                **kwargs
            )
            # Add custom filters
            self._add_filters()
        except ImportError:
            raise ImportError("jinja2 is required for Jinja2Engine")

    def _add_filters(self):
        """Add custom Jinja2 filters."""
        def to_camel_case(s: str) -> str:
            """Convert string to CamelCase."""
            words = s.replace('_', ' ').replace('-', ' ').split()
            return ''.join(word.capitalize() for word in words)

        def to_pascal_case(s: str) -> str:
            """Convert string to PascalCase."""
            return to_camel_case(s)

        def to_snake_case(s: str) -> str:
            """Convert string to snake_case."""
            import re
            s = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s)
            return s.lower()

        self.env.filters['camel_case'] = to_camel_case
        self.env.filters['pascal_case'] = to_pascal_case
        self.env.filters['snake_case'] = to_snake_case

    def render(self, template: str, context: Dict[str, Any]) -> str:
        compiled_template = self.env.from_string(template)
        return compiled_template.render(**context)

    def render_file(self, template_path: Union[str, Path], context: Dict[str, Any]) -> str:
        try:
            template = self.env.get_template(str(template_path))
            return template.render(**context)
        except Exception as e:
            raise TemplateError(f"Failed to render template {template_path}: {str(e)}")


class DjangoEngine(TemplateEngine):
    """Django template engine."""

    def __init__(self, template_dirs: Optional[list] = None, **kwargs):
        super().__init__(**kwargs)
        try:
            from django.template import Template, Context
            from django.conf import settings

            # Configure Django if not already configured
            if not settings.configured:
                template_dirs = template_dirs or []
                settings.configure(
                    TEMPLATES=[{
                        'BACKEND': 'django.template.backends.django.DjangoTemplates',
                        'DIRS': template_dirs,
                        'OPTIONS': kwargs,
                    }],
                    **kwargs
                )
                import django
                django.setup()

        except ImportError:
            raise ImportError("django is required for DjangoEngine")

    def render(self, template: str, context: Dict[str, Any]) -> str:
        from django.template import Template, Context
        template_obj = Template(template)
        context_obj = Context(context)
        return template_obj.render(context_obj)

    def render_file(self, template_path: Union[str, Path], context: Dict[str, Any]) -> str:
        # Django template loading is handled by the loader
        with open(template_path, 'r', encoding='utf-8') as f:
            template_content = f.read()
        return self.render(template_content, context)


class TemplateManager:
    """Manager for template engines and templates."""

    def __init__(self):
        self.engines: Dict[str, TemplateEngine] = {}
        self.templates: Dict[str, Dict[str, str]] = {}
        self.default_engine = "mustache"

    def register_engine(self, name: str, engine: TemplateEngine):
        """Register a template engine."""
        self.engines[name] = engine

    def get_engine(self, name: Optional[str] = None) -> TemplateEngine:
        """Get a template engine by name."""
        engine_name = name or self.default_engine
        if engine_name not in self.engines:
            raise TemplateError(f"Template engine '{engine_name}' not registered")
        return self.engines[engine_name]

    def load_template(self, name: str, path: Union[str, Path], engine: Optional[str] = None):
        """Load a template from file."""
        if name not in self.templates:
            self.templates[name] = {}

        engine_name = engine or self.default_engine
        with open(path, 'r', encoding='utf-8') as f:
            self.templates[name][engine_name] = f.read()

    def render_template(self, name: str, context: Dict[str, Any],
                       engine: Optional[str] = None) -> str:
        """Render a loaded template."""
        if name not in self.templates:
            raise TemplateError(f"Template '{name}' not loaded")

        engine_name = engine or self.default_engine
        if engine_name not in self.templates[name]:
            raise TemplateError(f"Template '{name}' not available for engine '{engine_name}'")

        template_engine = self.get_engine(engine_name)
        return template_engine.render(self.templates[name][engine_name], context)

    def render_template_file(self, template_path: Union[str, Path],
                           context: Dict[str, Any], engine: Optional[str] = None) -> str:
        """Render a template directly from file."""
        template_engine = self.get_engine(engine)
        return template_engine.render_file(template_path, context)


# Global template manager
template_manager = TemplateManager()

# Initialize default engines
try:
    template_manager.register_engine("mustache", MustacheEngine())
except ImportError:
    pass

try:
    template_manager.register_engine("jinja2", Jinja2Engine())
except ImportError:
    pass

try:
    template_manager.register_engine("django", DjangoEngine())
except ImportError:
    pass
