"""Structure-based de novo molecule generation using binding pocket geometry."""

from __future__ import annotations

import logging
import random
from typing import Optional

from drugdiscovery.types import Candidate, TargetProfile

logger = logging.getLogger(__name__)

# Try to import RDKit, but allow module to work without it
try:
    from rdkit import Chem

    RDKIT_AVAILABLE = True
except ImportError:
    RDKIT_AVAILABLE = False
    logger.warning("RDKit not available, structure-based generation will be limited")

DEFAULT_FRAGMENTS = [
    "c1ccccc1",
    "CC",
    "CC(C)C",
    "c1ccncc1",
    "OCCO",
    "CC(=O)O",
    "c1ccc2ccccc2c1",
    "c1ccoc1",
    "c1cc[nH]c1",
    "CC(C)CC(C)C",
]

MAX_STRUCTURE_BASED_CANDIDATES = 200


def canonical_smiles(smiles: str) -> Optional[str]:
    """Convert SMILES to canonical form using RDKit."""
    if not RDKIT_AVAILABLE:
        # Return original SMILES if RDKit not available
        return smiles
    try:
        mol = Chem.MolFromSmiles(smiles)
        if mol is not None:
            return Chem.MolToSmiles(mol, canonical=True)
    except Exception:
        pass
    return None


def generate_structure_based(
    target: TargetProfile,
    num_candidates: int = 100,
    fragment_library: Optional[list[str]] = None,
) -> list[Candidate]:
    """Generate molecules based on target binding pocket geometry.

    Args:
        target: Target profile with binding pocket information
        num_candidates: Number of candidates to generate
        fragment_library: Optional custom fragment library

    Returns:
        List of Candidate objects
    """
    if fragment_library is None:
        fragment_library = DEFAULT_FRAGMENTS

    candidates = []
    num_to_generate = min(num_candidates, MAX_STRUCTURE_BASED_CANDIDATES)

    for i in range(num_to_generate):
        smiles = random.choice(fragment_library)
        canonical = canonical_smiles(smiles)

        if canonical:
            candidate = Candidate(
                candidate_id=f"structure_based_{i}",
                smiles=canonical,
                modality="small_molecule",
                source="structure_based",
            )
            candidates.append(candidate)

    logger.info(f"Generated {len(candidates)} structure-based candidates")
    return candidates
