---
type: snippet
language: python
tags: [python, retry, error-handling, decorator]
---

# Retry a function call with exponential backoff

## Description

A decorator that retries a function on a configurable set of exception types,
with exponential backoff and optional jitter. Useful for transient failures
against external services - HTTP 429 / 503 responses, database connection
timeouts, and cloud SDK throttling errors. The decorator logs each retry at
WARNING level and raises the last exception if all attempts are exhausted.

## When to use

Use when calling an external service that fails transiently and where retrying
after a short delay is safe and expected to succeed. Good candidates:

- Third-party REST APIs that return 429 (rate limit) or 503 (service unavailable)
- Database connection establishment (not queries - see "When NOT to use")
- Cloud SDK calls that document retry-ability (S3 GetObject, SQS SendMessage)
- Payment provider webhooks where the provider will retry anyway, but your
  handler should be robust

## When NOT to use

- Operations that are **not idempotent** - retrying a payment charge without
  a deduplication key causes double charges. Add idempotency before adding retry.
- Long-running database transactions - retry at the transaction boundary, not
  the individual query level. Retrying a query mid-transaction does not roll
  back prior writes.
- Cases where the caller needs to distinguish "failed on attempt 1" from "failed
  after 3 attempts" for business logic - the decorator collapses that distinction.

## Prerequisites / dependencies

- Python 3.9 or later (uses `type | None` union syntax; change to `Optional`
  for older versions)
- Standard library only (`functools`, `time`, `logging`, `random`)

## Code

```python
import functools
import logging
import random
import time
from collections.abc import Callable
from typing import Any

logger = logging.getLogger(__name__)


def retry(
    exceptions: tuple[type[Exception], ...] = (Exception,),
    max_attempts: int = 3,
    base_delay: float = 1.0,
    backoff_factor: float = 2.0,
    jitter: bool = True,
) -> Callable:
    """
    Retry a function on specified exceptions with exponential backoff.

    Args:
        exceptions: Tuple of exception types that trigger a retry.
        max_attempts: Total number of attempts (including the first call).
        base_delay: Seconds to wait before the first retry.
        backoff_factor: Multiplier applied to the delay after each failure.
        jitter: If True, adds up to 10 % random jitter to avoid thundering herd.

    Returns:
        Decorator that wraps the target function with retry logic.

    Raises:
        The last caught exception if all attempts are exhausted.
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            delay = base_delay
            last_exc: Exception | None = None

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    last_exc = exc
                    if attempt == max_attempts:
                        logger.warning(
                            "%s failed after %d attempts: %s",
                            func.__qualname__,
                            max_attempts,
                            exc,
                        )
                        raise

                    sleep_time = delay * (1 + random.uniform(0, 0.1) if jitter else 1)
                    logger.warning(
                        "%s attempt %d/%d failed (%s). Retrying in %.2fs.",
                        func.__qualname__,
                        attempt,
                        max_attempts,
                        exc,
                        sleep_time,
                    )
                    time.sleep(sleep_time)
                    delay *= backoff_factor

            raise last_exc  # unreachable, but satisfies type checkers

        return wrapper
    return decorator
```

## Example usage

```python
import httpx

# Retry on transient HTTP errors from an external API
@retry(
    exceptions=(httpx.HTTPStatusError, httpx.ConnectError),
    max_attempts=4,
    base_delay=0.5,
    backoff_factor=2.0,
)
def fetch_exchange_rates(base_currency: str) -> dict:
    response = httpx.get(
        f"https://api.rates.example.com/v1/rates/{base_currency}",
        timeout=10.0,
    )
    response.raise_for_status()
    return response.json()


# Retry on connection errors only (not query errors)
@retry(
    exceptions=(ConnectionError,),
    max_attempts=3,
    base_delay=2.0,
)
def get_db_connection():
    return connect_to_database(host="db.internal.example.net", port=5432)
```

## See also

- [[ADR-001-adopt-postgres-over-sqlite]] - context for the database connection patterns
- [[2026-06-15-connection-pool-exhaustion]] - real incident where retry on
  connection establishment would have masked the root cause; prefer fixing
  the pool over retrying
