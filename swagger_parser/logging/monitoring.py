"""
Performance monitoring utilities.
"""

import time
import psutil
from typing import Dict, Any, List, Optional, Callable
from contextlib import contextmanager
from dataclasses import dataclass

from .metrics import Timer, Counter, Gauge, metrics_collector
from .config import get_logger

logger = get_logger(__name__)


@dataclass
class PerformanceMetrics:
    """Performance metrics data."""
    operation: str
    duration: float
    memory_usage_mb: float
    cpu_percent: float
    timestamp: float


class PerformanceMonitor:
    """Monitor performance of operations."""

    def __init__(self):
        self.metrics: List[PerformanceMetrics] = []
        self._process = psutil.Process()
        self._operation_timer = metrics_collector.create_timer(
            "operation_duration",
            "Time spent on operations"
        )
        self._operation_counter = metrics_collector.create_counter(
            "operation_count",
            "Number of operations performed"
        )
        self._memory_gauge = metrics_collector.create_gauge(
            "memory_usage_mb",
            "Current memory usage in MB"
        )
        self._cpu_gauge = metrics_collector.create_gauge(
            "cpu_usage_percent",
            "Current CPU usage percentage"
        )

    @contextmanager
    def monitor(self, operation_name: str, log_details: bool = True):
        """
        Context manager to monitor operation performance.

        Args:
            operation_name: Name of the operation being monitored
            log_details: Whether to log performance details
        """
        start_time = time.time()
        start_memory = self._process.memory_info().rss / 1024 / 1024  # MB
        start_cpu = self._process.cpu_percent()

        self._operation_counter.increment()

        try:
            yield
        finally:
            end_time = time.time()
            end_memory = self._process.memory_info().rss / 1024 / 1024  # MB
            end_cpu = self._process.cpu_percent()

            duration = end_time - start_time
            memory_delta = end_memory - start_memory
            cpu_delta = end_cpu - start_cpu

            # Record metrics
            self._operation_timer.total_time += duration
            self._operation_timer.call_count += 1
            self._memory_gauge.set(end_memory)
            self._cpu_gauge.set(end_cpu)

            metrics = PerformanceMetrics(
                operation=operation_name,
                duration=duration,
                memory_usage_mb=memory_delta,
                cpu_percent=cpu_delta,
                timestamp=end_time
            )

            self.metrics.append(metrics)

            if log_details:
                logger.info(
                    "operation_completed",
                    operation=operation_name,
                    duration_seconds=round(duration, 3),
                    memory_delta_mb=round(memory_delta, 2),
                    cpu_delta_percent=round(cpu_delta, 2),
                    total_operations=self._operation_counter.value
                )

    def get_metrics_summary(self) -> Dict[str, Any]:
        """Get summary of collected metrics."""
        if not self.metrics:
            return {}

        total_duration = sum(m.duration for m in self.metrics)
        avg_memory = sum(m.memory_usage_mb for m in self.metrics) / len(self.metrics)
        max_memory = max(m.memory_usage_mb for m in self.metrics)
        total_cpu = sum(m.cpu_percent for m in self.metrics)

        return {
            "total_operations": len(self.metrics),
            "total_duration": total_duration,
            "average_duration": total_duration / len(self.metrics),
            "average_memory_delta": avg_memory,
            "max_memory_delta": max_memory,
            "total_cpu_percent": total_cpu,
            "operations": [
                {
                    "name": m.operation,
                    "duration": m.duration,
                    "memory_delta": m.memory_usage_mb,
                    "cpu_percent": m.cpu_percent,
                    "timestamp": m.timestamp
                }
                for m in self.metrics
            ]
        }

    def clear_metrics(self):
        """Clear collected metrics."""
        self.metrics.clear()

    def export_metrics(self, format: str = "dict") -> Any:
        """
        Export metrics in specified format.

        Args:
            format: Export format ('dict', 'json', 'prometheus')

        Returns:
            Exported metrics
        """
        if format == "dict":
            return self.get_metrics_summary()
        elif format == "json":
            import json
            return json.dumps(self.get_metrics_summary(), indent=2)
        elif format == "prometheus":
            return metrics_collector.export_prometheus()
        else:
            raise ValueError(f"Unsupported export format: {format}")


def monitor_operation(operation_name: Optional[str] = None):
    """
    Decorator to monitor function performance.

    Args:
        operation_name: Optional name for the operation (defaults to function name)

    Returns:
        Decorated function
    """
    def decorator(func: Callable) -> Callable:
        monitor = PerformanceMonitor()

        def wrapper(*args, **kwargs):
            name = operation_name or f"{func.__module__}.{func.__name__}"
            with monitor.monitor(name):
                return func(*args, **kwargs)
        return wrapper
    return decorator


# Global performance monitor instance
performance_monitor = PerformanceMonitor()


@contextmanager
def track_performance(operation_name: str):
    """
    Context manager for tracking performance.

    Args:
        operation_name: Name of the operation
    """
    with performance_monitor.monitor(operation_name):
        yield


def log_system_info():
    """Log system information."""
    try:
        memory = psutil.virtual_memory()
        cpu_count = psutil.cpu_count()
        cpu_freq = psutil.cpu_freq()

        logger.info(
            "system_info",
            total_memory_gb=round(memory.total / (1024**3), 2),
            available_memory_gb=round(memory.available / (1024**3), 2),
            cpu_count=cpu_count,
            cpu_freq_mhz=round(cpu_freq.current, 2) if cpu_freq else None
        )
    except Exception as e:
        logger.warning("Failed to collect system info", error=str(e))


# Initialize system info logging
log_system_info()
