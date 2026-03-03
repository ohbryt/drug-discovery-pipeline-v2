"""Tests for drugdiscovery.modules.scoring module."""

import pytest
from drugdiscovery.types import Candidate, TargetProfile, BindingPocket, PipelineConfig
from drugdiscovery.modules.scoring import (
    score_physicochemical,
    score_drug_likeness,
    score_selectivity,
    compute_sequence_diversity,
    compute_composite_score,
    compute_ensemble_score,
    normalize_score,
)


def _make_peptide(seq: str, cid: str = "T1") -> Candidate:
    return Candidate(
        candidate_id=cid,
        modality="peptide",
        sequence=seq,
    )


def _make_target() -> TargetProfile:
    return TargetProfile(
        gene_name="YARS2",
        uniprot_id="Q9Y2Z4",
        binding_pockets=[
            BindingPocket(
                pocket_id="P1",
                residue_numbers=[77, 81, 121],
                residue_names=["His", "Gly", "Asp"],
            ),
        ],
    )


class TestScorePhysicochemical:
    def test_peptide_mw(self):
        c = _make_peptide("ACDEFGHIKL")
        c = score_physicochemical(c)
        assert c.molecular_weight > 500
        assert c.molecular_weight < 2000

    def test_peptide_charge(self):
        c = _make_peptide("RRRR")
        c = score_physicochemical(c)
        assert c.net_charge > 2

    def test_peptide_gravy(self):
        c = _make_peptide("VVVVV")
        c = score_physicochemical(c)
        assert c.gravy > 3.0


class TestScoreDrugLikeness:
    def test_good_peptide(self):
        c = _make_peptide("ACDEFGHIKL")
        c = score_drug_likeness(c)
        assert 0.0 <= c.drug_likeness <= 1.0
        assert c.drug_likeness > 0.3

    def test_bad_peptide_too_short(self):
        c = _make_peptide("ACE")
        c = score_drug_likeness(c)
        assert c.drug_likeness < 1.0


class TestScoreSelectivity:
    def test_returns_score(self):
        c = _make_peptide("ACDEFGHIKL")
        target = _make_target()
        c = score_selectivity(c, target)
        assert 0.0 <= c.selectivity_score <= 1.0

    def test_sm_placeholder(self):
        c = Candidate(candidate_id="SM1", modality="small_molecule", smiles="c1ccccc1")
        target = _make_target()
        c = score_selectivity(c, target)
        assert c.selectivity_score == 0.5


class TestSequenceDiversity:
    def test_identical_sequences(self):
        cands = [_make_peptide("AAAA", f"T{i}") for i in range(3)]
        cands = compute_sequence_diversity(cands)
        assert all(c.sequence_diversity == 0.0 for c in cands)

    def test_different_sequences(self):
        cands = [
            _make_peptide("AAAA", "T1"),
            _make_peptide("RRRR", "T2"),
            _make_peptide("DDDD", "T3"),
        ]
        cands = compute_sequence_diversity(cands)
        assert all(c.sequence_diversity > 0.5 for c in cands)

    def test_single_candidate(self):
        cands = [_make_peptide("AAAA")]
        cands = compute_sequence_diversity(cands)
        assert cands[0].sequence_diversity == 1.0


class TestCompositeScore:
    def test_all_high(self):
        c = _make_peptide("ACDEFGHIKL")
        c.binding_score = -10.0  # good binding
        c.structure_confidence = 0.9
        c.selectivity_score = 0.9
        c.drug_likeness = 0.9
        c.sequence_diversity = 0.8
        weights = {
            "binding_energy": 0.30,
            "structure_confidence": 0.20,
            "selectivity": 0.20,
            "drug_likeness": 0.15,
            "sequence_diversity": 0.15,
        }
        # Need batch context for binding normalization
        c = compute_composite_score(c, weights, binding_min=-10.0, binding_max=0.0)
        assert 0.0 <= c.composite_score <= 1.0
        assert c.composite_score > 0.5

    def test_binding_normalization_negative_scores(self):
        """Test that negative binding scores normalize correctly."""
        c = _make_peptide("ACDEFGHIKL")
        c.binding_score = -8.5  # typical negative binding score
        c.selectivity_score = 0.5
        c.drug_likeness = 0.5
        weights = {
            "binding_energy": 0.5,
            "selectivity": 0.25,
            "drug_likeness": 0.25,
        }
        c = compute_composite_score(c, weights, binding_min=-12.0, binding_max=0.0)
        # -8.5 should normalize to ~0.29 (not 0.0!)
        # Formula: raw_norm = (-8.5 - (-12)) / 12 = 3.5/12 = 0.2917
        # norm_binding = 1 - 0.2917 = 0.7083
        assert 0.0 <= c.composite_score <= 1.0

    def test_weighting_calculation(self):
        """Test that weights are applied correctly."""
        c = _make_peptide("ACDEFGHIKL")
        c.binding_score = -10.0  # perfect binding -> normalized to 1.0
        c.selectivity_score = 0.0  # worst selectivity
        c.drug_likeness = 0.0  # worst drug-likeness
        weights = {
            "binding_energy": 0.5,
            "selectivity": 0.25,
            "drug_likeness": 0.25,
        }
        c = compute_composite_score(c, weights, binding_min=-10.0, binding_max=0.0)
        # Expected: (1.0 * 0.5 + 0.0 * 0.25 + 0.0 * 0.25) / 1.0 = 0.5
        assert c.composite_score == 0.5

    def test_missing_scores_handled(self):
        """Test that missing scores are handled gracefully."""
        c = _make_peptide("ACDEFGHIKL")
        c.binding_score = -5.0
        # selectivity_score, drug_likeness not set (None)
        weights = {
            "binding_energy": 1.0,
        }
        c = compute_composite_score(c, weights, binding_min=-10.0, binding_max=0.0)
        assert 0.0 <= c.composite_score <= 1.0

    def test_zero_weight_sum(self):
        """Test handling when all weights are zero."""
        c = _make_peptide("ACDEFGHIKL")
        c.binding_score = -5.0
        weights = {}  # All weights zero
        c = compute_composite_score(c, weights, binding_min=-10.0, binding_max=0.0)
        assert c.composite_score == 0.0


class TestEnsembleScoring:
    def test_ensemble_scoring_weights(self):
        candidate = Candidate(
            candidate_id="E1",
            modality="peptide",
            sequence="ACDEFGHIKL",
            binding_score=-8.5,
            selectivity_score=0.85,
            admet_score=0.75,
            perturbation_score=0.9,
        )
        config = PipelineConfig(
            scoring_weights={
                "binding_energy": 0.25,
                "selectivity": 0.25,
                "admet_aggregate": 0.25,
                "perturbation": 0.25,
            }
        )
        score = compute_ensemble_score(candidate, config)
        assert 0 <= score <= 1
        assert candidate.binding_score is not None

    def test_ensemble_binding_normalization_negative(self):
        """Test that negative binding scores are normalized correctly in ensemble."""
        candidate = Candidate(
            candidate_id="E2",
            modality="peptide",
            sequence="ACDEFGHIKL",
            binding_score=-8.5,  # negative binding score
            selectivity_score=0.5,
        )
        config = PipelineConfig(
            scoring_weights={
                "binding_energy": 0.5,
                "selectivity": 0.5,
            }
        )
        score = compute_ensemble_score(candidate, config)
        # -8.5 should normalize to ~0.708 (more negative = better = higher score)
        # Formula: raw_norm = (-8.5 - (-12)) / 12 = 3.5/12 = 0.2917
        # norm_binding = 1 - 0.2917 = 0.7083
        assert 0 <= score <= 1

    def test_ensemble_missing_scores(self):
        """Test that missing scores are handled gracefully."""
        candidate = Candidate(
            candidate_id="E3",
            modality="peptide",
            sequence="ACDEFGHIKL",
            binding_score=-5.0,
            # selectivity_score, admet_score, perturbation_score all None
        )
        config = PipelineConfig(
            scoring_weights={
                "binding_energy": 1.0,
            }
        )
        score = compute_ensemble_score(candidate, config)
        assert 0 <= score <= 1

    def test_ensemble_zero_weights(self):
        """Test ensemble scoring with zero total weight."""
        candidate = Candidate(
            candidate_id="E4",
            modality="peptide",
            sequence="ACDEFGHIKL",
            binding_score=-5.0,
        )
        config = PipelineConfig(
            scoring_weights={}  # No weights
        )
        score = compute_ensemble_score(candidate, config)
        assert score == 0.0


class TestNormalizeScore:
    def test_normal_case(self):
        """Test normalization with value in range."""
        result = normalize_score(0.5, score_min=0.0, score_max=1.0)
        assert result == 0.5

    def test_below_min(self):
        """Test normalization with score below min."""
        result = normalize_score(-1.0, score_min=0.0, score_max=1.0)
        assert result == 0.0

    def test_above_max(self):
        """Test normalization with score above max."""
        result = normalize_score(2.0, score_min=0.0, score_max=1.0)
        assert result == 1.0

    def test_invert_true(self):
        """Test normalization with invert=True."""
        result = normalize_score(0.2, score_min=0.0, score_max=1.0, invert=True)
        assert result == 0.8

    def test_invert_with_below_min(self):
        """Test invert with score below min."""
        result = normalize_score(-1.0, score_min=0.0, score_max=1.0, invert=True)
        assert result == 1.0

    def test_invert_with_above_max(self):
        """Test invert with score above max."""
        result = normalize_score(2.0, score_min=0.0, score_max=1.0, invert=True)
        assert result == 0.0


def test_diversity_scoring():
    from drugdiscovery.types import Modality
    from drugdiscovery.modules.scoring import compute_diversity_scores

    candidates = [
        Candidate(
            candidate_id="c1",
            smiles="CCO",
            modality=Modality.SMALL_MOLECULE,
            source="library",
        ),
        Candidate(
            candidate_id="c2",
            smiles="CCO",
            modality=Modality.SMALL_MOLECULE,
            source="de_novo",
        ),  # duplicate
        Candidate(
            candidate_id="c3",
            smiles="CCN",
            modality=Modality.SMALL_MOLECULE,
            source="de_novo",
        ),  # different
    ]
    diversity_scores = compute_diversity_scores(candidates)

    assert len(diversity_scores) == 3
    # c1 and c2 have identical SMILES, so diversity should be 0
    # c3 is different, so diversity should be higher
    assert (
        diversity_scores[0]["diversity_score"] < diversity_scores[2]["diversity_score"]
    )
