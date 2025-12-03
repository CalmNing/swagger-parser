"""
Retry mechanisms and circuit breaker patterns for error handling.
"""

import time
import logging
from typing import Callable, Any, Optional, Type
from functools import wraps
from enum import Enum

from .base import NetworkError

logger = logging.getLogger(__name__)


class RetryStrategy(Enum):
    """Retry strategies."""
    FIXED = "fixed"
    EXPONENTIAL = "exponential"
    LINEAR = "linear"


class CircuitBreakerState(Enum):
    """Circuit breaker states."""
    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"


class CircuitBreaker:
    """Circuit breaker implementation."""

    def __init__(
        self,
        failure_threshold: int = 5,
        recovery_timeout: float = 60.0,
        expected_exception: Type[Exception] = Exception
    ):
        """
        Initialize circuit breaker.

        Args:
            failure_threshold: Number of failures before opening circuit
            recovery_timeout: Time to wait before attempting recovery
            expected_exception: Exception type to monitor
        """
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.expected_exception = expected_exception

        self.state = CircuitBreakerState.CLOSED
        self.failure_count = 0
        self.last_failure_time = None

    def __call__(self, func: Callable) -> Callable:
        """Decorator to apply circuit breaker to function."""
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            if self.state == CircuitBreakerState.OPEN:
                if self._should_attempt_reset():
                    self.state = CircuitBreakerState.HALF_OPEN
                    logger.info("Circuit breaker moving to HALF_OPEN state")
                else:
                    raise CircuitBreakerOpenException(
                        f"Circuit breaker is OPEN for {func.__name__}"
                    )

            try:
                result = func(*args, **kwargs)
                self._on_success()
                return result
            except self.expected_exception as e:
                self._on_failure()
                raise

        return wrapper

    def _should_attempt_reset(self) -> bool:
        """Check if enough time has passed to attempt recovery."""
        if self.last_failure_time is None:
            return True
        return time.time() - self.last_failure_time >= self.recovery_timeout

    def _on_success(self):
        """Handle successful operation."""
        if self.state == CircuitBreakerState.HALF_OPEN:
            self.state = CircuitBreakerState.CLOSED
            self.failure_count = 0
            logger.info("Circuit breaker reset to CLOSED state")

    def _on_failure(self):
        """Handle failed operation."""
        self.failure_count += 1
        self.last_failure_time = time.time()

        if self.failure_count >= self.failure_threshold:
            self.state = CircuitBreakerState.OPEN
            logger.warning(f"Circuit breaker opened after {self.failure_count} failures")


class CircuitBreakerOpenException(Exception):
    """Exception raised when circuit breaker is open."""
    pass


def retry(
    max_attempts: int = 3,
    delay: float = 1.0,
    strategy: RetryStrategy = RetryStrategy.EXPONENTIAL,
    backoff_multiplier: float = 2.0,
    exceptions: tuple[Type[Exception], ...] = (Exception,),
    on_retry: Optional[Callable[[Exception, int], None]] = None
) -> Callable:
    """
    Decorator to retry function calls on failure.

    Args:
        max_attempts: Maximum number of retry attempts
        delay: Initial delay between retries
        strategy: Retry delay strategy
        backoff_multiplier: Multiplier for delay calculation
        exceptions: Exception types to retry on
        on_retry: Callback function called on retry

    Returns:
        Decorated function
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None

            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e

                    if attempt < max_attempts - 1:
                        retry_delay = _calculate_delay(delay, attempt, strategy, backoff_multiplier)

                        if on_retry:
                            on_retry(e, attempt + 1)

                        logger.warning(
                            f"Attempt {attempt + 1} failed for {func.__name__}, "
                            f"retrying in {retry_delay:.2f}s: {str(e)}"
                        )

                        time.sleep(retry_delay)
                    else:
                        logger.error(
                            f"All {max_attempts} attempts failed for {func.__name__}: {str(e)}"
                        )

            raise last_exception

        return wrapper
    return decorator


def _calculate_delay(
    base_delay: float,
    attempt: int,
    strategy: RetryStrategy,
    multiplier: float
) -> float:
    """Calculate delay for retry attempt."""
    if strategy == RetryStrategy.FIXED:
        return base_delay
    elif strategy == RetryStrategy.LINEAR:
        return base_delay * (attempt + 1)
    elif strategy == RetryStrategy.EXPONENTIAL:
        return base_delay * (multiplier ** attempt)
    else:
        return base_delay


# Pre-configured decorators for common use cases
retry_network = retry(
    max_attempts=3,
    delay=1.0,
    strategy=RetryStrategy.EXPONENTIAL,
    exceptions=(NetworkError, ConnectionError, TimeoutError),
    on_retry=lambda e, attempt: logger.info(f"Network retry attempt {attempt}")
)

circuit_breaker = CircuitBreaker(
    failure_threshold=5,
    recovery_timeout=60.0,
    expected_exception=NetworkError
)
