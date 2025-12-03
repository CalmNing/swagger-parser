"""
swagger 解析器的基础异常类。
"""

from typing import Optional, Dict, Any


class SwaggerParseError(Exception):
    """解析错误的基础异常。"""

    def __init__(
        self,
        message: str,
        source: Optional[str] = None,
        line: Optional[int] = None,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.source = source
        self.line = line
        self.details = details or {}
        super().__init__(self._format_message())

    def _format_message(self) -> str:
        """使用额外上下文格式化错误消息。"""
        msg_parts = [self.message]

        if self.source:
            msg_parts.append(f"source: {self.source}")

        if self.line is not None:
            msg_parts.append(f"line: {self.line}")

        if self.details:
            msg_parts.append(f"details: {self.details}")

        return " | ".join(msg_parts)


class GenerationError(Exception):
    """代码生成错误的基础异常。"""

    def __init__(
        self,
        message: str,
        component: Optional[str] = None,
        template: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.component = component
        self.template = template
        self.details = details or {}
        super().__init__(self._format_message())

    def _format_message(self) -> str:
        """Format the error message with additional context."""
        msg_parts = [self.message]

        if self.component:
            msg_parts.append(f"component: {self.component}")

        if self.template:
            msg_parts.append(f"template: {self.template}")

        if self.details:
            msg_parts.append(f"details: {self.details}")

        return " | ".join(msg_parts)


class ValidationError(Exception):
    """Exception for validation errors."""

    def __init__(
        self,
        message: str,
        field: Optional[str] = None,
        value: Optional[str] = None,
        rule: Optional[str] = None
    ):
        self.message = message
        self.field = field
        self.value = value
        self.rule = rule
        super().__init__(self._format_message())

    def _format_message(self) -> str:
        """Format the error message with additional context."""
        msg_parts = [self.message]

        if self.field:
            msg_parts.append(f"field: {self.field}")

        if self.value:
            msg_parts.append(f"value: {self.value}")

        if self.rule:
            msg_parts.append(f"rule: {self.rule}")

        return " | ".join(msg_parts)


class ConfigurationError(Exception):
    """Exception for configuration errors."""

    def __init__(
        self,
        message: str,
        key: Optional[str] = None,
        value: Optional[str] = None,
        source: Optional[str] = None
    ):
        self.message = message
        self.key = key
        self.value = value
        self.source = source
        super().__init__(self._format_message())

    def _format_message(self) -> str:
        """Format the error message with additional context."""
        msg_parts = [self.message]

        if self.key:
            msg_parts.append(f"key: {self.key}")

        if self.value:
            msg_parts.append(f"value: {self.value}")

        if self.source:
            msg_parts.append(f"source: {self.source}")

        return " | ".join(msg_parts)


class TemplateError(Exception):
    """Exception for template processing errors."""

    def __init__(
        self,
        message: str,
        template_name: Optional[str] = None,
        engine: Optional[str] = None,
        context: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.template_name = template_name
        self.engine = engine
        self.context = context or {}
        super().__init__(self._format_message())

    def _format_message(self) -> str:
        """Format the error message with additional context."""
        msg_parts = [self.message]

        if self.template_name:
            msg_parts.append(f"template: {self.template_name}")

        if self.engine:
            msg_parts.append(f"engine: {self.engine}")

        return " | ".join(msg_parts)


class NetworkError(Exception):
    """Exception for network-related errors."""

    def __init__(
        self,
        message: str,
        url: Optional[str] = None,
        status_code: Optional[int] = None,
        timeout: Optional[float] = None
    ):
        self.message = message
        self.url = url
        self.status_code = status_code
        self.timeout = timeout
        super().__init__(self._format_message())

    def _format_message(self) -> str:
        """Format the error message with additional context."""
        msg_parts = [self.message]

        if self.url:
            msg_parts.append(f"url: {self.url}")

        if self.status_code is not None:
            msg_parts.append(f"status: {self.status_code}")

        if self.timeout is not None:
            msg_parts.append(f"timeout: {self.timeout}")

        return " | ".join(msg_parts)
