"""WSGI middleware applying a keyed rate limit by client address."""

from .token_bucket import KeyedLimiter


class RateLimitMiddleware:
    def __init__(self, app, requests_per_second: float = 10.0, burst: float = 20.0):
        self.app = app
        self.limiter = KeyedLimiter(capacity=burst, refill_rate=requests_per_second)

    def __call__(self, environ, start_response):
        client = environ.get("HTTP_X_FORWARDED_FOR") or environ.get("REMOTE_ADDR", "unknown")
        client = client.split(",")[0].strip()
        if not self.limiter.check(client):
            start_response("429 Too Many Requests", [("Content-Type", "text/plain"), ("Retry-After", "1")])
            return [b"rate limit exceeded"]
        return self.app(environ, start_response)
