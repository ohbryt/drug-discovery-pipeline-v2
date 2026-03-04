from drugdiscovery.types import TargetProfile, PipelineConfig, Modality
from drugdiscovery.modules.de_novo_peptide import generate_peptides_with_fallback


def test_peptide_generation_with_fallback():
    target = TargetProfile(
        gene_name="GLP1R",
        uniprot_id="P43220",
        sequence="MALWMRLLPLLSSLAALRLPPATLWASLGPASL...",
    )

    config = PipelineConfig(
        modality=Modality.PEPTIDE,
    )

    candidates = generate_peptides_with_fallback(config, target)
    assert len(candidates) > 0
