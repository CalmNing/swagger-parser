"""
Custom exceptions for the swagger parser.
"""

from .base import (
    SwaggerParseError,
    GenerationError,
    ValidationError,
    ConfigurationError,
    TemplateError,
    NetworkError,
)
from .handlers import (
    handle_errors,
    error_context,
    validate_input,
    ensure_not_none,
    ensure_not_empty,
    safe_call,
)
from .retry import (
    retry,
    RetryStrategy,
    CircuitBreaker,
    CircuitBreakerState,
    CircuitBreakerOpenException,
    retry_network,
    circuit_breaker,
)

__all__ = [
    "SwaggerParseError",
    "GenerationError",
    "ValidationError",
    "ConfigurationError",
    "TemplateError",
    "NetworkError",
    "handle_errors",
    "error_context",
    "validate_input",
    "ensure_not_none",
    "ensure_not_empty",
    "safe_call",
    "retry",
    "RetryStrategy",
    "CircuitBreaker",
    "CircuitBreakerState",
    "CircuitBreakerOpenException",
    "retry_network",
    "circuit_breaker",
]
