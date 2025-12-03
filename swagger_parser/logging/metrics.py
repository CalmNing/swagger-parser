"""
Metrics collection and monitoring utilities.
"""

import time
from typing import Dict, Any, Optional, Callable
from dataclasses import dataclass, field
from collections import defaultdict, Counter as CollectionsCounter
import threading


@dataclass
class Metric:
    """Base metric class."""
    name: str
    description: str = ""
    labels: Dict[str, str] = field(default_factory=dict)


@dataclass
class Counter(Metric):
    """Counter metric for counting events."""
    value: int = 0

    def increment(self, amount: int = 1) -> None:
        """Increment counter by amount."""
        self.value += amount

    def reset(self) -> None:
        """Reset counter to zero."""
        self.value = 0


@dataclass
class Gauge(Metric):
    """Gauge metric for measuring values."""
    value: float = 0.0

    def set(self, value: float) -> None:
        """Set gauge value."""
        self.value = value

    def increment(self, amount: float = 1.0) -> None:
        """Increment gauge by amount."""
        self.value += amount

    def decrement(self, amount: float = 1.0) -> None:
        """Decrement gauge by amount."""
        self.value -= amount


@dataclass
class Histogram(Metric):
    """Histogram metric for measuring distributions."""
    buckets: list = field(default_factory=lambda: [0.1, 0.5, 1.0, 2.5, 5.0, 10.0])
    counts: Dict[float, int] = field(default_factory=dict)
    sum: float = 0.0
    count: int = 0

    def observe(self, value: float) -> None:
        """Observe a value."""
        self.sum += value
        self.count += 1

        # Update buckets
        for bucket in self.buckets:
            if value <= bucket:
                self.counts[bucket] = self.counts.get(bucket, 0) + 1


@dataclass
class Timer(Metric):
    """Timer metric for measuring durations."""
    start_time: Optional[float] = None
    total_time: float = 0.0
    call_count: int = 0

    def start(self) -> None:
        """Start the timer."""
        self.start_time = time.time()

    def stop(self) -> float:
        """Stop the timer and return elapsed time."""
        if self.start_time is None:
            return 0.0

        elapsed = time.time() - self.start_time
        self.total_time += elapsed
        self.call_count += 1
        self.start_time = None
        return elapsed

    def time(self, func: Callable) -> Callable:
        """Decorator to time function execution."""
        def wrapper(*args, **kwargs):
            self.start()
            try:
                return func(*args, **kwargs)
            finally:
                self.stop()
        return wrapper

    @property
    def average_time(self) -> float:
        """Get average execution time."""
        return self.total_time / self.call_count if self.call_count > 0 else 0.0


class MetricsCollector:
    """Collector for various metrics."""

    def __init__(self):
        self.counters: Dict[str, Counter] = {}
        self.gauges: Dict[str, Gauge] = {}
        self.histograms: Dict[str, Histogram] = {}
        self.timers: Dict[str, Timer] = {}
        self._lock = threading.RLock()

    def create_counter(self, name: str, description: str = "", labels: Dict[str, str] = None) -> Counter:
        """Create a new counter metric."""
        with self._lock:
            if name in self.counters:
                return self.counters[name]

            counter = Counter(name=name, description=description, labels=labels or {})
            self.counters[name] = counter
            return counter

    def create_gauge(self, name: str, description: str = "", labels: Dict[str, str] = None) -> Gauge:
        """Create a new gauge metric."""
        with self._lock:
            if name in self.gauges:
                return self.gauges[name]

            gauge = Gauge(name=name, description=description, labels=labels or {})
            self.gauges[name] = gauge
            return gauge

    def create_histogram(self, name: str, description: str = "", buckets: list = None,
                        labels: Dict[str, str] = None) -> Histogram:
        """Create a new histogram metric."""
        with self._lock:
            if name in self.histograms:
                return self.histograms[name]

            histogram = Histogram(
                name=name,
                description=description,
                buckets=buckets or [0.1, 0.5, 1.0, 2.5, 5.0, 10.0],
                labels=labels or {}
            )
            self.histograms[name] = histogram
            return histogram

    def create_timer(self, name: str, description: str = "", labels: Dict[str, str] = None) -> Timer:
        """Create a new timer metric."""
        with self._lock:
            if name in self.timers:
                return self.timers[name]

            timer = Timer(name=name, description=description, labels=labels or {})
            self.timers[name] = timer
            return timer

    def get_counter(self, name: str) -> Optional[Counter]:
        """Get a counter by name."""
        return self.counters.get(name)

    def get_gauge(self, name: str) -> Optional[Gauge]:
        """Get a gauge by name."""
        return self.gauges.get(name)

    def get_histogram(self, name: str) -> Optional[Histogram]:
        """Get a histogram by name."""
        return self.histograms.get(name)

    def get_timer(self, name: str) -> Optional[Timer]:
        """Get a timer by name."""
        return self.timers.get(name)

    def collect_all(self) -> Dict[str, Any]:
        """Collect all metrics data."""
        with self._lock:
            return {
                "counters": {name: vars(counter) for name, counter in self.counters.items()},
                "gauges": {name: vars(gauge) for name, gauge in self.gauges.items()},
                "histograms": {name: vars(histogram) for name, histogram in self.histograms.items()},
                "timers": {name: vars(timer) for name, timer in self.timers.items()},
                "timestamp": time.time()
            }

    def reset_all(self) -> None:
        """Reset all metrics."""
        with self._lock:
            for counter in self.counters.values():
                counter.reset()

            for gauge in self.gauges.values():
                gauge.set(0.0)

            for histogram in self.histograms.values():
                histogram.counts.clear()
                histogram.sum = 0.0
                histogram.count = 0

            for timer in self.timers.values():
                timer.total_time = 0.0
                timer.call_count = 0
                timer.start_time = None

    def export_prometheus(self) -> str:
        """Export metrics in Prometheus format."""
        lines = []

        with self._lock:
            # Export counters
            for name, counter in self.counters.items():
                lines.append(f"# HELP {name} {counter.description}")
                lines.append(f"# TYPE {name} counter")
                labels = ",".join(f'{k}="{v}"' for k, v in counter.labels.items())
                if labels:
                    lines.append(f'{name}{{{labels}}} {counter.value}')
                else:
                    lines.append(f'{name} {counter.value}')

            # Export gauges
            for name, gauge in self.gauges.items():
                lines.append(f"# HELP {name} {gauge.description}")
                lines.append(f"# TYPE {name} gauge")
                labels = ",".join(f'{k}="{v}"' for k, v in gauge.labels.items())
                if labels:
                    lines.append(f'{name}{{{labels}}} {gauge.value}')
                else:
                    lines.append(f'{name} {gauge.value}')

            # Export histograms
            for name, histogram in self.histograms.items():
                lines.append(f"# HELP {name} {histogram.description}")
                lines.append(f"# TYPE {name} histogram")

                # Buckets
                for bucket in histogram.buckets:
                    count = histogram.counts.get(bucket, 0)
                    labels = f"le=\"{bucket}\""
                    if histogram.labels:
                        extra_labels = ",".join(f'{k}="{v}"' for k, v in histogram.labels.items())
                        labels += f",{extra_labels}"
                    lines.append(f'{name}_bucket{{{labels}}} {count}')

                # Sum and count
                labels = ""
                if histogram.labels:
                    labels = "{" + ",".join(f'{k}="{v}"' for k, v in histogram.labels.items()) + "}"

                lines.append(f'{name}_sum{labels} {histogram.sum}')
                lines.append(f'{name}_count{labels} {histogram.count}')

        return "\n".join(lines)


# Global metrics collector
metrics_collector = MetricsCollector()
