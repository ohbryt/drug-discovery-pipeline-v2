"""Performance benchmarks for key operations."""

import pytest
import time


def test_benchmark_scoring_performance():
    """Benchmark candidate scoring performance."""
    from drugdiscovery.modules.scoring import compute_ensemble_score, normalize_score
    from drugdiscovery.types import Candidate, Modality, PipelineConfig

    candidates = []
    for i in range(100):
        c = Candidate(
            candidate_id=f"test_{i}",
            smiles=f"CC{i}O",
            modality=Modality.SMALL_MOLECULE,
            binding_score=-8.5,
            selectivity_score=0.8,
            admet_score=0.7,
        )
        candidates.append(c)

    config = PipelineConfig(
        scoring_weights={
            "binding_energy": 0.25,
            "selectivity": 0.25,
            "admet_aggregate": 0.25,
            "perturbation": 0.25,
        }
    )

    start = time.time()
    for c in candidates:
        score = compute_ensemble_score(c, config)
    elapsed = time.time() - start

    # Should complete 100 candidates in under 1 second
    assert elapsed < 1.0, f"Scoring took {elapsed:.2f}s, expected < 1.0s"


def test_benchmark_normalize_score():
    """Benchmark score normalization."""
    from drugdiscovery.modules.scoring import normalize_score

    start = time.time()
    for _ in range(10000):
        normalize_score(-8.5, score_min=-12.0, score_max=0.0, invert=True)
    elapsed = time.time() - start

    # Should complete 10000 calls in under 1 second
    assert elapsed < 1.0, f"Normalization took {elapsed:.2f}s, expected < 1.0s"


def test_benchmark_diversity_scoring():
    """Benchmark diversity scoring."""
    from drugdiscovery.modules.scoring import compute_diversity_scores
    from drugdiscovery.types import Candidate, Modality

    candidates = [
        Candidate(
            candidate_id=f"c{i}", smiles=f"CC{i}O", modality=Modality.SMALL_MOLECULE
        )
        for i in range(20)
    ]

    start = time.time()
    scores = compute_diversity_scores(candidates)
    elapsed = time.time() - start

    # Should complete in under 10 seconds (RDKit fingerprinting is slow)
    assert elapsed < 10.0, f"Diversity scoring took {elapsed:.2f}s, expected < 10.0s"
