"""Token bucket rate limiter with per-key buckets."""

import threading
import time


class TokenBucket:
    def __init__(self, capacity: float, refill_rate: float):
        if capacity <= 0 or refill_rate <= 0:
            raise ValueError("capacity and refill_rate must be positive")
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity
        self.last_refill = time.monotonic()
        self._lock = threading.Lock()

    def _refill(self) -> None:
        now = time.monotonic()
        elapsed = now - self.last_refill
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_rate)
        self.last_refill = now

    def try_acquire(self, tokens: float = 1.0) -> bool:
        with self._lock:
            self._refill()
            if self.tokens >= tokens:
                self.tokens -= tokens
                return True
            return False

    def acquire(self, tokens: float = 1.0, timeout: float | None = None) -> bool:
        deadline = None if timeout is None else time.monotonic() + timeout
        while True:
            if self.try_acquire(tokens):
                return True
            if deadline is not None and time.monotonic() > deadline:
                return False
            with self._lock:
                deficit = tokens - self.tokens
            time.sleep(max(deficit / self.refill_rate, 0.001))


class KeyedLimiter:
    """One bucket per key, e.g. per user or per IP."""

    def __init__(self, capacity: float, refill_rate: float, max_keys: int = 10000):
        self._buckets: dict[str, TokenBucket] = {}
        self._capacity = capacity
        self._refill_rate = refill_rate
        self._max_keys = max_keys
        self._lock = threading.Lock()

    def check(self, key: str, tokens: float = 1.0) -> bool:
        with self._lock:
            bucket = self._buckets.get(key)
            if bucket is None:
                if len(self._buckets) >= self._max_keys:
                    self._buckets.pop(next(iter(self._buckets)))
                bucket = TokenBucket(self._capacity, self._refill_rate)
                self._buckets[key] = bucket
        return bucket.try_acquire(tokens)
