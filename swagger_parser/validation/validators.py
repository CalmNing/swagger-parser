"""
Data validation and security utilities.
"""

import os
import re
import json
from pathlib import Path
from typing import Dict, Any, Optional, Union, List
from urllib.parse import urlparse

from ..exceptions import ValidationError, SwaggerParseError
from ..config import TypeConvert


# Security constants
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
MAX_URL_LENGTH = 2048
ALLOWED_SCHEMES = {'http', 'https', 'file'}
DANGEROUS_PATHS = {'/', '\\', '..', '~', '$', '`', '!'}

# Filename sanitization
INVALID_FILENAME_CHARS = r'[<>:"/\\|?*\x00-\x1f]'
MAX_FILENAME_LENGTH = 255


def validate_openapi_spec(spec: Dict[str, Any]) -> None:
    """
    Validate OpenAPI specification structure and content.

    Args:
        spec: OpenAPI specification dictionary

    Raises:
        ValidationError: If specification is invalid
    """
    if not isinstance(spec, dict):
        raise ValidationError("OpenAPI specification must be a dictionary")

    # Check required fields
    if 'openapi' not in spec:
        raise ValidationError("OpenAPI version is required")

    if 'info' not in spec:
        raise ValidationError("Info section is required")

    if 'paths' not in spec:
        raise ValidationError("Paths section is required")

    # Validate OpenAPI version
    openapi_version = spec['openapi']
    if not isinstance(openapi_version, str):
        raise ValidationError("OpenAPI version must be a string")

    if not openapi_version.startswith('3.'):
        raise ValidationError(f"Unsupported OpenAPI version: {openapi_version}")

    # Validate info section
    info = spec['info']
    if not isinstance(info, dict):
        raise ValidationError("Info section must be a dictionary")

    if 'title' not in info:
        raise ValidationError("API title is required in info section")

    if 'version' not in info:
        raise ValidationError("API version is required in info section")

    # Validate paths section
    paths = spec['paths']
    if not isinstance(paths, dict):
        raise ValidationError("Paths section must be a dictionary")

    if not paths:
        raise ValidationError("At least one path must be defined")

    # Validate each path
    for path, path_def in paths.items():
        if not isinstance(path_def, dict):
            raise ValidationError(f"Path definition for '{path}' must be a dictionary")

        # Check for HTTP methods
        http_methods = {'get', 'post', 'put', 'delete', 'patch', 'head', 'options', 'trace'}
        has_method = any(method in path_def for method in http_methods)
        if not has_method:
            raise ValidationError(f"Path '{path}' must have at least one HTTP method")


def validate_url(url: str, allow_file: bool = True) -> None:
    """
    Validate URL format and security.

    Args:
        url: URL to validate
        allow_file: Whether to allow file:// URLs

    Raises:
        ValidationError: If URL is invalid or insecure
    """
    if not isinstance(url, str):
        raise ValidationError("URL must be a string")

    if not url.strip():
        raise ValidationError("URL cannot be empty")

    if len(url) > MAX_URL_LENGTH:
        raise ValidationError(f"URL too long (max {MAX_URL_LENGTH} characters)")

    try:
        parsed = urlparse(url)
    except Exception as e:
        raise ValidationError(f"Invalid URL format: {str(e)}")

    # Check scheme
    allowed_schemes = ALLOWED_SCHEMES.copy()
    if not allow_file:
        allowed_schemes.discard('file')

    if parsed.scheme not in allowed_schemes:
        raise ValidationError(f"URL scheme '{parsed.scheme}' not allowed")

    # Prevent directory traversal in file URLs
    if parsed.scheme == 'file':
        path = parsed.path
        if any(dangerous in path for dangerous in DANGEROUS_PATHS):
            raise ValidationError("Potentially dangerous path in file URL")

    # Basic hostname validation
    if parsed.hostname and not _is_valid_hostname(parsed.hostname):
        raise ValidationError(f"Invalid hostname: {parsed.hostname}")


def _is_valid_hostname(hostname: str) -> bool:
    """Check if hostname is valid."""
    if not hostname:
        return False

    # Remove trailing dot
    if hostname.endswith('.'):
        hostname = hostname[:-1]

    # Check length
    if len(hostname) > 253:
        return False

    # Check each label
    labels = hostname.split('.')
    for label in labels:
        if not label:
            return False
        if len(label) > 63:
            return False
        if not re.match(r'^[a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?$', label):
            return False

    return True


def validate_file_path(file_path: str, check_exists: bool = True) -> None:
    """
    Validate file path for security and correctness.

    Args:
        file_path: File path to validate
        check_exists: Whether to check if file exists

    Raises:
        ValidationError: If file path is invalid or insecure
    """
    if not isinstance(file_path, str):
        raise ValidationError("File path must be a string")

    if not file_path.strip():
        raise ValidationError("File path cannot be empty")

    # Convert to Path for safer handling
    try:
        path = Path(file_path).resolve()
    except Exception as e:
        raise ValidationError(f"Invalid file path: {str(e)}")

    # Check for dangerous paths
    path_str = str(path)
    if any(dangerous in path_str for dangerous in DANGEROUS_PATHS):
        raise ValidationError("Potentially dangerous path detected")

    # Check if path exists (if requested)
    if check_exists and not path.exists():
        raise ValidationError(f"File does not exist: {file_path}")

    # Check file size
    if path.exists() and path.is_file():
        check_file_size_limit(path)


def check_file_size_limit(file_path: Union[str, Path], max_size: int = MAX_FILE_SIZE) -> None:
    """
    Check if file size is within limits.

    Args:
        file_path: Path to file
        max_size: Maximum allowed size in bytes

    Raises:
        ValidationError: If file is too large
    """
    path = Path(file_path)

    try:
        size = path.stat().st_size
        if size > max_size:
            raise ValidationError(
                f"File too large: {size} bytes (max {max_size} bytes)",
                value=str(size)
            )
    except OSError as e:
        raise ValidationError(f"Cannot check file size: {str(e)}")


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename to prevent security issues.

    Args:
        filename: Original filename

    Returns:
        Sanitized filename
    """
    if not filename:
        return "unnamed"

    # Remove invalid characters
    sanitized = re.sub(INVALID_FILENAME_CHARS, '_', filename)

    # Remove leading/trailing dots and spaces
    sanitized = sanitized.strip('. ')

    # Limit length
    if len(sanitized) > MAX_FILENAME_LENGTH:
        name, ext = os.path.splitext(sanitized)
        max_name_len = MAX_FILENAME_LENGTH - len(ext)
        sanitized = name[:max_name_len] + ext

    # Ensure not empty
    if not sanitized:
        sanitized = "unnamed"

    return sanitized


def validate_template_data(data: Dict[str, Any]) -> None:
    """
    Validate template data for security.

    Args:
        data: Template data dictionary

    Raises:
        ValidationError: If template data contains dangerous content
    """
    def check_value(value: Any, path: str = "") -> None:
        if isinstance(value, dict):
            for key, val in value.items():
                check_value(val, f"{path}.{key}" if path else key)
        elif isinstance(value, list):
            for i, item in enumerate(value):
                check_value(item, f"{path}[{i}]")
        elif isinstance(value, str):
            # Check for potentially dangerous content
            dangerous_patterns = [
                r'__\w+__',  # Dunder methods
                r'<script',  # Script tags
                r'javascript:',  # JavaScript URLs
                r'data:',  # Data URLs
            ]

            for pattern in dangerous_patterns:
                if re.search(pattern, value, re.IGNORECASE):
                    raise ValidationError(
                        f"Potentially dangerous content detected in template data: {pattern}",
                        field=path,
                        value=value[:100] + "..." if len(value) > 100 else value
                    )

    check_value(data)


def validate_json_schema(schema: Dict[str, Any]) -> None:
    """
    Validate JSON schema structure.

    Args:
        schema: JSON schema dictionary

    Raises:
        ValidationError: If schema is invalid
    """
    if not isinstance(schema, dict):
        raise ValidationError("JSON schema must be a dictionary")

    # Check for required schema fields
    if '$schema' in schema:
        schema_url = schema['$schema']
        if not isinstance(schema_url, str) or not schema_url.startswith('http'):
            raise ValidationError("Invalid $schema URL")

    # Basic structure validation
    if 'type' in schema:
        allowed_types = {'object', 'array', 'string', 'number', 'integer', 'boolean', 'null'}
        schema_type = schema['type']
        if isinstance(schema_type, str):
            if schema_type not in allowed_types:
                raise ValidationError(f"Invalid schema type: {schema_type}")
        elif isinstance(schema_type, list):
            for t in schema_type:
                if t not in allowed_types:
                    raise ValidationError(f"Invalid schema type in array: {t}")

    # Validate nested schemas
    nested_keys = ['properties', 'items', 'allOf', 'anyOf', 'oneOf', 'not']
    for key in nested_keys:
        if key in schema:
            value = schema[key]
            if isinstance(value, dict):
                validate_json_schema(value)
            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, dict):
                        validate_json_schema(item)
