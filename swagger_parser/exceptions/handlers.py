"""
Error handling utilities and decorators.
"""

import functools
import logging
from typing import Callable, Any, Optional, Type, Union
from contextlib import contextmanager

from .base import SwaggerParseError, GenerationError, ValidationError

logger = logging.getLogger(__name__)


def handle_errors(
    error_types: tuple[Type[Exception], ...] = (Exception,),
    reraise: bool = True,
    log_error: bool = True,
    default_message: Optional[str] = None
) -> Callable:
    """
    Decorator to handle exceptions in functions.

    Args:
        error_types: Tuple of exception types to catch
        reraise: Whether to re-raise the exception after handling
        log_error: Whether to log the error
        default_message: Default error message if none provided

    Returns:
        Decorated function
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            try:
                return func(*args, **kwargs)
            except error_types as e:
                if log_error:
                    logger.error(
                        f"Error in {func.__name__}: {str(e)}",
                        exc_info=True,
                        extra={
                            'function': func.__name__,
                            'args': str(args),
                            'kwargs': str(kwargs)
                        }
                    )

                if reraise:
                    if default_message and not str(e):
                        raise type(e)(default_message) from e
                    raise

                return None

        return wrapper
    return decorator


@contextmanager
def error_context(context_info: Optional[dict] = None):
    """
    Context manager for providing additional error context.

    Args:
        context_info: Additional context information
    """
    try:
        yield
    except Exception as e:
        if context_info:
            # Add context to the exception if it supports it
            if hasattr(e, 'details'):
                e.details.update(context_info)
            elif hasattr(e, '__dict__'):
                e.__dict__.update(context_info)

        logger.error(
            f"Error in context: {str(e)}",
            extra=context_info,
            exc_info=True
        )
        raise


def validate_input(value: Any, validator: Callable[[Any], bool], error_message: str) -> None:
    """
    Validate input value and raise ValidationError if invalid.

    Args:
        value: Value to validate
        validator: Validation function
        error_message: Error message for invalid values

    Raises:
        ValidationError: If validation fails
    """
    if not validator(value):
        raise ValidationError(error_message, value=str(value))


def ensure_not_none(value: Any, name: str) -> Any:
    """
    Ensure value is not None.

    Args:
        value: Value to check
        name: Name of the value for error message

    Returns:
        The value if not None

    Raises:
        ValidationError: If value is None
    """
    if value is None:
        raise ValidationError(f"{name} cannot be None", field=name)
    return value


def ensure_not_empty(value: Union[str, list, dict], name: str) -> Union[str, list, dict]:
    """
    Ensure value is not empty.

    Args:
        value: Value to check
        name: Name of the value for error message

    Returns:
        The value if not empty

    Raises:
        ValidationError: If value is empty
    """
    if not value:
        raise ValidationError(f"{name} cannot be empty", field=name)
    return value


def safe_call(func: Callable, *args, default: Any = None, **kwargs) -> Any:
    """
    Safely call a function with error handling.

    Args:
        func: Function to call
        *args: Positional arguments
        default: Default value to return on error
        **kwargs: Keyword arguments

    Returns:
        Function result or default value on error
    """
    try:
        return func(*args, **kwargs)
    except Exception as e:
        logger.warning(f"Safe call failed for {func.__name__}: {str(e)}")
        return default
