"""
用于性能优化的缓存工具。
"""

import hashlib
import json
import time
from pathlib import Path
from typing import Dict, Any, Optional, Union, List, Tuple
import asyncio
from concurrent.futures import ThreadPoolExecutor
import functools
from collections import OrderedDict
from threading import Lock
import heapq


class LRUCache:
    """LRU（最近最少使用）缓存实现。"""

    def __init__(self, capacity: int = 100):
        """
        初始化 LRU 缓存。

        参数:
            capacity: 最大存储项目数
        """
        self.capacity = capacity
        self.cache: OrderedDict[str, Dict[str, Any]] = OrderedDict()
        self.lock = Lock()

    def get(self, key: str) -> Optional[Any]:
        """
        从缓存中获取值。

        参数:
            key: 缓存键

        返回:
            缓存的值或未找到时返回 None
        """
        with self.lock:
            if key in self.cache:
                # Move to end (most recently used)
                value = self.cache[key]
                self.cache.move_to_end(key)
                return value['data']
            return None

    def put(self, key: str, value: Any, timestamp: Optional[float] = None):
        """
        Put value in cache.

        Args:
            key: Cache key
            value: Value to cache
            timestamp: Timestamp (defaults to current time)
        """
        with self.lock:
            if timestamp is None:
                timestamp = time.time()

            cache_data = {
                'data': value,
                'timestamp': timestamp
            }

            if key in self.cache:
                # Update existing entry
                self.cache.move_to_end(key)
            else:
                # Add new entry
                if len(self.cache) >= self.capacity:
                    # Remove least recently used
                    self.cache.popitem(last=False)

            self.cache[key] = cache_data

    def clear(self):
        """Clear all cache entries."""
        with self.lock:
            self.cache.clear()

    def size(self) -> int:
        """Get current cache size."""
        with self.lock:
            return len(self.cache)


class LFUCache:
    """LFU (Least Frequently Used) cache implementation."""

    def __init__(self, capacity: int = 100):
        """
        Initialize LFU cache.

        Args:
            capacity: Maximum number of items to store
        """
        self.capacity = capacity
        self.cache: Dict[str, Dict[str, Any]] = {}
        self.freq: Dict[str, int] = {}
        self.freq_list: Dict[int, OrderedDict[str, None]] = {}
        self.min_freq = 0
        self.lock = Lock()

    def get(self, key: str) -> Optional[Any]:
        """
        Get value from cache.

        Args:
            key: Cache key

        Returns:
            Cached value or None if not found
        """
        with self.lock:
            if key in self.cache:
                self._update_frequency(key)
                return self.cache[key]['data']
            return None

    def put(self, key: str, value: Any, timestamp: Optional[float] = None):
        """
        Put value in cache.

        Args:
            key: Cache key
            value: Value to cache
            timestamp: Timestamp (defaults to current time)
        """
        with self.lock:
            if timestamp is None:
                timestamp = time.time()

            cache_data = {
                'data': value,
                'timestamp': timestamp
            }

            if key in self.cache:
                # Update existing entry
                self.cache[key] = cache_data
                self._update_frequency(key)
            else:
                # Add new entry
                if len(self.cache) >= self.capacity:
                    # Remove least frequently used
                    self._evict_lfu()

                self.cache[key] = cache_data
                self.freq[key] = 1
                self.min_freq = 1
                if 1 not in self.freq_list:
                    self.freq_list[1] = OrderedDict()
                self.freq_list[1][key] = None

    def _update_frequency(self, key: str):
        """Update frequency of a key."""
        freq = self.freq[key]
        self.freq_list[freq].pop(key)

        if not self.freq_list[freq]:
            del self.freq_list[freq]
            if freq == self.min_freq:
                self.min_freq += 1

        freq += 1
        self.freq[key] = freq

        if freq not in self.freq_list:
            self.freq_list[freq] = OrderedDict()
        self.freq_list[freq][key] = None

    def _evict_lfu(self):
        """Evict least frequently used item."""
        if not self.freq_list:
            return

        # Remove first item from lowest frequency list
        key = next(iter(self.freq_list[self.min_freq]))
        self.freq_list[self.min_freq].pop(key)
        if not self.freq_list[self.min_freq]:
            del self.freq_list[self.min_freq]

        del self.cache[key]
        del self.freq[key]

    def clear(self):
        """Clear all cache entries."""
        with self.lock:
            self.cache.clear()
            self.freq.clear()
            self.freq_list.clear()
            self.min_freq = 0

    def size(self) -> int:
        """Get current cache size."""
        with self.lock:
            return len(self.cache)


class Cache:
    """Advanced file-based cache with multiple strategies and TTL support."""

    def __init__(
        self,
        cache_dir: Union[str, Path] = ".cache",
        ttl: int = 3600,
        memory_strategy: str = "lru",
        memory_capacity: int = 100
    ):
        """
        Initialize cache.

        Args:
            cache_dir: Cache directory path
            ttl: Time to live in seconds (default: 1 hour)
            memory_strategy: Memory cache strategy ('lru', 'lfu', or 'none')
            memory_capacity: Memory cache capacity
        """
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.ttl = ttl

        # Initialize memory cache based on strategy
        if memory_strategy == "lru":
            self._memory_cache = LRUCache(memory_capacity)
        elif memory_strategy == "lfu":
            self._memory_cache = LFUCache(memory_capacity)
        else:
            self._memory_cache = None

    def _get_cache_key(self, key: str) -> str:
        """Generate cache key hash."""
        return hashlib.md5(key.encode()).hexdigest()

    def _get_cache_path(self, key: str) -> Path:
        """Get cache file path."""
        cache_key = self._get_cache_key(key)
        return self.cache_dir / f"{cache_key}.json"

    def get(self, key: str) -> Optional[Any]:
        """
        Get value from cache.

        Args:
            key: Cache key

        Returns:
            Cached value or None if not found/expired
        """
        current_time = time.time()

        # Check memory cache first
        if self._memory_cache is not None:
            cached_value = self._memory_cache.get(key)
            if cached_value is not None:
                # Check if memory cache entry is still valid
                # Note: We assume memory cache entries are valid if present
                return cached_value

        # Check file cache
        cache_path = self._get_cache_path(key)
        if cache_path.exists():
            try:
                with open(cache_path, 'r', encoding='utf-8') as f:
                    cached_data = json.load(f)

                if current_time - cached_data.get('timestamp', 0) < self.ttl:
                    # Update memory cache
                    if self._memory_cache is not None:
                        self._memory_cache.put(key, cached_data['data'], cached_data['timestamp'])
                    return cached_data['data']
                else:
                    # Remove expired cache file
                    cache_path.unlink()
            except (json.JSONDecodeError, KeyError, OSError):
                # Remove corrupted cache file
                try:
                    cache_path.unlink()
                except OSError:
                    pass

        return None

    def set(self, key: str, value: Any):
        """
        Set value in cache.

        Args:
            key: Cache key
            value: Value to cache
        """
        current_time = time.time()
        cache_data = {
            'data': value,
            'timestamp': current_time
        }

        # Update memory cache
        if self._memory_cache is not None:
            self._memory_cache.put(key, value, current_time)

        # Update file cache
        cache_path = self._get_cache_path(key)
        try:
            with open(cache_path, 'w', encoding='utf-8') as f:
                json.dump(cache_data, f, ensure_ascii=False, indent=2)
        except OSError:
            # Ignore file write errors
            pass

    def clear(self):
        """Clear all cache."""
        if self._memory_cache is not None:
            self._memory_cache.clear()

        # Remove all cache files
        for cache_file in self.cache_dir.glob("*.json"):
            try:
                cache_file.unlink()
            except OSError:
                pass

    def cleanup_expired(self):
        """Remove expired cache files."""
        current_time = time.time()

        for cache_file in self.cache_dir.glob("*.json"):
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cached_data = json.load(f)

                if current_time - cached_data.get('timestamp', 0) > self.ttl:
                    cache_file.unlink()
            except (json.JSONDecodeError, OSError):
                # Remove corrupted files
                try:
                    cache_file.unlink()
                except OSError:
                    pass


class CachedParser:
    """Parser with caching support."""

    def __init__(self, parser, cache_dir: Union[str, Path] = ".cache"):
        """
        Initialize cached parser.

        Args:
            parser: The parser to cache
            cache_dir: Cache directory
        """
        self.parser = parser
        self.cache = Cache(cache_dir)

    def parse(self, source: str) -> Dict[str, Any]:
        """
        Parse with caching.

        Args:
            source: Source to parse

        Returns:
            Parsed data
        """
        # Use source as cache key
        cached_result = self.cache.get(source)
        if cached_result is not None:
            return cached_result

        # Parse and cache
        result = self.parser.parse(source)
        self.cache.set(source, result)
        return result


def cached(ttl: int = 3600, cache_dir: Union[str, Path] = ".cache"):
    """
    Decorator to add caching to functions.

    Args:
        ttl: Time to live in seconds
        cache_dir: Cache directory

    Returns:
        Decorated function
    """
    def decorator(func):
        cache = Cache(cache_dir, ttl)

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Create cache key from function name and arguments
            key_parts = [func.__name__]
            key_parts.extend(str(arg) for arg in args)
            key_parts.extend(f"{k}={v}" for k, v in sorted(kwargs.items()))
            cache_key = "|".join(key_parts)

            # Check cache
            cached_result = cache.get(cache_key)
            if cached_result is not None:
                return cached_result

            # Execute function and cache result
            result = func(*args, **kwargs)
            cache.set(cache_key, result)
            return result

        return wrapper
    return decorator


class AsyncProcessor:
    """Asynchronous processing utilities."""

    def __init__(self, max_concurrent: int = 4):
        """
        Initialize async processor.

        Args:
            max_concurrent: Maximum number of worker threads
        """
        self.executor = ThreadPoolExecutor(max_workers=max_concurrent)

    async def run_in_executor(self, func, *args, **kwargs):
        """
        Run function in thread pool executor.

        Args:
            func: Function to run
            *args: Positional arguments
            **kwargs: Keyword arguments

        Returns:
            Function result
        """
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(self.executor, func, *args, **kwargs)

    def shutdown(self):
        """Shutdown the executor."""
        self.executor.shutdown(wait=True)


# Global instances
default_cache = Cache()
async_processor = AsyncProcessor()
