"""Tests for ADMETlab3 API client with circuit breaker and fallback."""

import pytest


def test_admetlab3_fallback_on_failure():
    from drugdiscovery.tools.admetlab3 import ADMETLab3Client

    client = ADMETLab3Client()
    result = client.predict("CCO", fallback=True)

    assert result is not None
    # Should return fallback data with local computation
    assert "error" not in result or "fallback" in result
