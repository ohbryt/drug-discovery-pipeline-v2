"""Base API client with circuit breaker and error handling."""

from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from typing import Any, Optional

from drugdiscovery.utils.web import CircuitBreaker, CircuitBreakerOpen

logger = logging.getLogger(__name__)


class BaseAPIClient(ABC):
    def __init__(
        self,
        base_url: str,
        timeout: int = 30,
        circuit_failures: int = 3,
        circuit_timeout: int = 60,
    ):
        self.base_url = base_url
        self.timeout = timeout
        self.circuit_breaker = CircuitBreaker(
            failures=circuit_failures, timeout=circuit_timeout
        )

    @abstractmethod
    def fetch_data(self, query: dict[str, Any]) -> list[dict]:
        """Fetch data from the API. Implement in subclass."""
        pass

    def safe_fetch(self, query: dict[str, Any], default: Optional[list] = None) -> list:
        """Safely fetch data with circuit breaker and fallback."""
        default = default or []
        try:
            return self.circuit_breaker.call(self.fetch_data, query)
        except CircuitBreakerOpen:
            logger.warning(
                "%s: Circuit breaker is open, returning default",
                self.__class__.__name__,
            )
            return default
        except Exception as e:
            logger.warning("%s: API fetch failed: %s", self.__class__.__name__, e)
            return default
