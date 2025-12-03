"""
日志配置和工具。
"""

import sys
import logging
from pathlib import Path
from typing import Optional, Dict, Any
import structlog

# Removed circular import - will import when needed


def setup_logging(
    level: str = "INFO",
    format_type: str = "json",
    log_file: Optional[str] = None,
    enable_console: bool = True
) -> None:
    """
    为应用程序设置结构化日志。

    参数:
        level: 日志级别（DEBUG、INFO、WARNING、ERROR、CRITICAL）
        format_type: 日志格式（'json' 或 'console'）
        log_file: 可选的日志文件路径
        enable_console: 是否启用控制台日志
    """
    # Convert string level to logging level
    numeric_level = getattr(logging, level.upper(), logging.INFO)

    # Configure standard logging
    root_logger = logging.getLogger()
    root_logger.setLevel(numeric_level)

    # Remove existing handlers
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    # Configure structlog
    if format_type == "json":
        # JSON logging for production
        structlog.configure(
            processors=[
                structlog.stdlib.filter_by_level,
                structlog.stdlib.add_logger_name,
                structlog.stdlib.add_log_level,
                structlog.stdlib.PositionalArgumentsFormatter(),
                structlog.processors.TimeStamper(fmt="iso"),
                structlog.processors.StackInfoRenderer(),
                structlog.processors.format_exc_info,
                structlog.processors.UnicodeDecoder(),
                structlog.processors.JSONRenderer()
            ],
            context_class=dict,
            logger_factory=structlog.stdlib.LoggerFactory(),
            wrapper_class=structlog.stdlib.BoundLogger,
            cache_logger_on_first_use=True,
        )
    else:
        # Console logging for development
        structlog.configure(
            processors=[
                structlog.stdlib.filter_by_level,
                structlog.stdlib.add_logger_name,
                structlog.stdlib.add_log_level,
                structlog.stdlib.PositionalArgumentsFormatter(),
                structlog.processors.TimeStamper(fmt="%Y-%m-%d %H:%M:%S"),
                structlog.processors.StackInfoRenderer(),
                structlog.processors.format_exc_info,
                structlog.processors.UnicodeDecoder(),
                _ConsoleRenderer()
            ],
            context_class=dict,
            logger_factory=structlog.stdlib.LoggerFactory(),
            wrapper_class=structlog.stdlib.BoundLogger,
            cache_logger_on_first_use=True,
        )

    # Add console handler
    if enable_console:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(numeric_level)
        formatter = _get_formatter(format_type)
        console_handler.setFormatter(formatter)
        root_logger.addHandler(console_handler)

    # Add file handler
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)

        file_handler = logging.FileHandler(log_path, encoding='utf-8')
        file_handler.setLevel(numeric_level)
        formatter = _get_formatter("json")  # Always use JSON for files
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)


class _ConsoleRenderer:
    """Custom console renderer for development."""

    def __call__(self, logger, name, event_dict):
        level = event_dict.get('level', 'INFO')
        timestamp = event_dict.get('timestamp', '')
        logger_name = event_dict.get('logger', '')

        # Color coding for different levels
        colors = {
            'DEBUG': '\033[36m',    # Cyan
            'INFO': '\033[32m',     # Green
            'WARNING': '\033[33m',  # Yellow
            'ERROR': '\033[31m',    # Red
            'CRITICAL': '\033[35m', # Magenta
        }
        reset = '\033[0m'

        color = colors.get(level, reset)

        # Format message
        parts = []
        if timestamp:
            parts.append(f"{color}{timestamp}{reset}")
        if logger_name:
            parts.append(f"{color}[{logger_name}]{reset}")
        parts.append(f"{color}{level:<8}{reset}")
        parts.append(event_dict.get('event', ''))

        # Add extra fields
        extras = {k: v for k, v in event_dict.items()
                 if k not in {'event', 'level', 'timestamp', 'logger'}}
        if extras:
            parts.append(f"{color}{extras}{reset}")

        return ' '.join(parts)


def _get_formatter(format_type: str) -> logging.Formatter:
    """Get appropriate formatter based on format type."""
    if format_type == "json":
        return logging.Formatter('%(message)s')
    else:
        return logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )


def get_logger(name: str) -> structlog.BoundLogger:
    """
    Get a configured logger instance.

    Args:
        name: Logger name

    Returns:
        Configured logger instance
    """
    return structlog.get_logger(name)


def init_from_config() -> None:
    """Initialize logging from configuration."""
    try:
        # Lazy import to avoid circular dependency
        from ..config.manager import config_manager
        app_config = config_manager.load_config()
        log_config = app_config.logging

        setup_logging(
            level=log_config.level,
            format_type="console" if log_config.level == "DEBUG" else "json",
            log_file=log_config.file_path,
            enable_console=True
        )
    except Exception:
        # Fallback to basic logging
        setup_logging(level="INFO", format_type="console")


# Initialize logging on import
init_from_config()
