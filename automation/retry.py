"""Retry with exponential backoff, so a routine doesn't die on the first failure."""
import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


def retry(fn: Callable[[], T], *, attempts: int = 3, base_delay: float = 0.1,
          sleep: Callable[[float], None] = time.sleep) -> T:
    if attempts < 1:
        raise ValueError("attempts must be >= 1")
    last_error: Exception | None = None
    for attempt in range(attempts):
        try:
            return fn()
        except Exception as exc:  # noqa: BLE001 - generic automation retry
            last_error = exc
            if attempt < attempts - 1:
                sleep(base_delay * (2 ** attempt))
    assert last_error is not None
    raise last_error
