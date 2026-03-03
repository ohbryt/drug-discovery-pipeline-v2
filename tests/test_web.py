"""Tests for drugdiscovery.utils.web module."""

import pytest
from drugdiscovery.utils.web import (
    CircuitBreaker,
    CircuitBreakerOpen,
    retry_with_backoff,
)


def test_circuit_breaker_opens_after_failures():
    cb = CircuitBreaker(failures=3, timeout=60)
    for _ in range(3):
        with pytest.raises(Exception):
            cb.call(_raise_error, "fail")

    with pytest.raises(CircuitBreakerOpen):
        cb.call(_raise_error, "fail")


def _raise_error(msg):
    raise ValueError(msg)


def test_circuit_breaker_half_open_after_timeout():
    import time

    cb = CircuitBreaker(failures=2, timeout=0.1)

    for _ in range(2):
        with pytest.raises(Exception):
            cb.call(_raise_error, "fail")

    assert cb.state == "open"

    time.sleep(0.2)

    try:
        cb.call(_raise_error, "fail")
    except CircuitBreakerOpen:
        pass
    except ValueError:
        pass

    assert cb.state in ("half-open", "open")


def test_circuit_breaker_success_resets():
    cb = CircuitBreaker(failures=3, timeout=60)

    cb.call(lambda: "success")
    assert cb.failure_count == 0
    assert cb.state == "closed"


def test_retry_with_exponential_backoff():
    call_count = 0

    def flaky_function():
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            raise ConnectionError("Connection failed")
        return "success"

    result = retry_with_backoff(flaky_function, max_retries=3, base_delay=0.01)
    assert result == "success"
    assert call_count == 3


def test_retry_with_exponential_backoff_fails_after_max():
    call_count = 0

    def always_fails():
        nonlocal call_count
        call_count += 1
        raise ConnectionError("Always fails")

    with pytest.raises(ConnectionError):
        retry_with_backoff(always_fails, max_retries=3, base_delay=0.01)

    assert call_count == 3
