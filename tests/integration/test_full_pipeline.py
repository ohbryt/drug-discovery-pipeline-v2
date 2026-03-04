"""Integration test for the full pipeline."""

import pytest
from drugdiscovery.pipeline import run_pipeline
from drugdiscovery.types import PipelineConfig, Modality, ModeOfAction


@pytest.mark.integration
@pytest.mark.slow
def test_full_pipeline_egfr_antagonist():
    """Test full pipeline with EGFR antagonist target."""
    config = PipelineConfig(
        target="EGFR",
        modality=Modality.SMALL_MOLECULE,
        mode=ModeOfAction.ANTAGONIST,
        top_n=5,
        device="cpu",
    )

    result_dir = run_pipeline(config)

    assert result_dir.exists()
    assert (result_dir / "scoring" / "top_5_candidates.csv").exists()
    assert (result_dir / "report" / "final_report.html").exists()


@pytest.mark.integration
@pytest.mark.slow
def test_full_pipeline_glp1r_agonist():
    """Test full pipeline with GLP1R agonist target."""
    config = PipelineConfig(
        target="GLP1R",
        modality=Modality.PEPTIDE,
        mode=ModeOfAction.AGONIST,
        top_n=3,
        device="cpu",
    )

    result_dir = run_pipeline(config)

    assert result_dir.exists()
    assert (result_dir / "report" / "final_report.html").exists()
