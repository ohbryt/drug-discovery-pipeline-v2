"""Test enhanced HTML report generation."""

import pytest
from pathlib import Path


def test_enhanced_html_report():
    """Test enhanced HTML report generation."""
    from drugdiscovery.modules.reporting import generate_enhanced_report
    from drugdiscovery.types import Candidate, TargetProfile, Modality
    import tempfile
    import os

    candidates = []
    for i in range(20):
        c = Candidate(
            candidate_id=f"c{i}",
            smiles=f"CC{i}O",
            modality=Modality.SMALL_MOLECULE,
            composite_score=0.8 - (i * 0.01),
            binding_score=-8.5 + i,
        )
        candidates.append(c)

    target = TargetProfile(
        gene_name="EGFR",
        uniprot_id="P00533",
    )

    with tempfile.TemporaryDirectory() as tmpdir:
        output_dir = Path(tmpdir)
        report_path = generate_enhanced_report(candidates, target, output_dir)

        assert report_path.exists()
        html = report_path.read_text()
        # Should contain interactive chart library
        assert "plotly" in html.lower() or "chart.js" in html.lower()
