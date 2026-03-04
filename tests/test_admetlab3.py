"""Tests for ADMETlab3 API client with circuit breaker and fallback."""

import pytest
from unittest.mock import patch


def test_admetlab3_fallback_on_failure():
    from drugdiscovery.tools.admetlab3 import ADMETLab3Client

    client = ADMETLab3Client()
    result = client.predict("CCO", fallback=True)

    assert result is not None
    assert result.get("source") == "local_fallback"


@patch("drugdiscovery.tools.admetlab3.post_with_retries")
def test_admetlab3_fallback_on_api_failure(mock_post):
    from drugdiscovery.tools.admetlab3 import ADMETLab3Client

    mock_post.side_effect = Exception("Connection error")

    client = ADMETLab3Client()
    result = client.predict("CCO", fallback=True)

    assert result.get("source") == "local_fallback"


def test_admetlab3_circuit_breaker_opens():
    from drugdiscovery.tools.admetlab3 import ADMETLab3Client
    from drugdiscovery.utils.web import CircuitBreakerOpen

    client = ADMETLab3Client()

    client._call_api = lambda smiles: (_ for _ in ()).throw(Exception("API down"))

    for _ in range(3):
        try:
            client.predict("CCO", fallback=False)
        except Exception:
            pass

    assert client.circuit_breaker.state == "open"

    with pytest.raises(CircuitBreakerOpen):
        client.predict("CCO", fallback=False)
