"""Tests for library screening module."""

import pytest

from drugdiscovery.modules.library_screening import screen_databases_parallel
from drugdiscovery.types import TargetProfile


def test_parallel_library_screening():
    target = TargetProfile(
        gene_name="EGFR",
        uniprot_id="P00533",
        sequence="MALWRLLPLL",
    )

    def mock_fetch(query):
        return [{"smiles": "CCO", "name": "ethanol"}]

    clients = [
        type("MockClient", (), {"safe_fetch": mock_fetch})(),
        type("MockClient", (), {"safe_fetch": mock_fetch})(),
    ]

    results = screen_databases_parallel(clients, target, max_workers=2)
    assert len(results) == 2
    assert all(isinstance(r, list) for r in results)
