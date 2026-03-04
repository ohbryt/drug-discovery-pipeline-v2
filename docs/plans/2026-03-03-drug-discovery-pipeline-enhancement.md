# Drug Discovery Pipeline Enhancement Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Transform the functional drug discovery pipeline into a production-ready, highly reliable, and feature-complete system with comprehensive testing, error resilience, and performance optimization.

**Architecture:** The pipeline follows a 9-module sequential architecture (M1-M9) with parallel branches for docking and perturbation analysis. This plan enhances reliability at every layer while introducing new capabilities.

**Tech Stack:** Python 3.10+, RDKit, PyTorch, FastAPI, SQLAlchemy, requests, BioPython

---

## Phase 1: API Reliability & Circuit Breaker Enhancements

### Task 1: Universal Circuit Breaker Implementation

**Files:**
- Modify: `drugdiscovery/utils/web.py`
- Test: `tests/test_web.py`

**Step 1: Add failing test for circuit breaker**

```python
import pytest
from drugdiscovery.utils.web import CircuitBreaker, CircuitBreakerOpen

def test_circuit_breaker_opens_after_failures():
    cb = CircuitBreaker(failures=3, timeout=60)
    for _ in range(3):
        with pytest.raises(Exception):
            cb.call(raise_error, "fail")
    
    with pytest.raises(CircuitBreakerOpen):
        cb.call(raise_error, "fail")

def raise_error(msg):
    raise ValueError(msg)
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_web.py::test_circuit_breaker_opens_after_failures -v`
Expected: FAIL with "module has no attribute 'CircuitBreaker'"

**Step 3: Implement circuit breaker**

```python
import time
import threading
from typing import TypeVar, Callable
from functools import wraps

T = TypeVar('T')

class CircuitBreakerOpen(Exception):
    pass

class CircuitBreaker:
    def __init__(self, failures: int = 3, timeout: int = 60):
        self.failures = failures
        self.timeout = timeout
        self.failure_count = 0
        self.last_failure_time = None
        self._lock = threading.Lock()
        self.state = "closed"
    
    def call(self, func: Callable[..., T], *args, **kwargs) -> T:
        with self._lock:
            if self.state == "open":
                if time.time() - self.last_failure_time >= self.timeout:
                    self.state = "half-open"
                else:
                    raise CircuitBreakerOpen("Circuit breaker is open")
        
        try:
            result = func(*args, **kwargs)
            with self._lock:
                self.failure_count = 0
                self.state = "closed"
            return result
        except Exception as e:
            with self._lock:
                self.failure_count += 1
                self.last_failure_time = time.time()
                if self.failure_count >= self.failures:
                    self.state = "open"
            raise
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_web.py::test_circuit_breaker_opens_after_failures -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/utils/web.py tests/test_web.py
git commit -m "feat: add circuit breaker for API resilience"
```

---

### Task 2: API Client Retry Logic with Exponential Backoff

**Files:**
- Modify: `drugdiscovery/utils/web.py`
- Test: `tests/test_web.py`

**Step 1: Add failing test for retry logic**

```python
def test_retry_with_exponential_backoff():
    call_count = 0
    
    def flaky_function():
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            raise ConnectionError("Connection failed")
        return "success"
    
    result = retry_with_backoff(flaky_function, max_retries=3, base_delay=0.01)
    assert result == "success"
    assert call_count == 3
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_web.py::test_retry_with_exponential_backoff -v`
Expected: FAIL

**Step 3: Implement retry logic**

```python
import time
import logging

logger = logging.getLogger(__name__)

def retry_with_backoff(
    func: Callable[..., T],
    max_retries: int = 3,
    base_delay: float = 1.0,
    max_delay: float = 60.0,
    exponential_base: float = 2.0,
    exceptions: tuple = (ConnectionError, TimeoutError)
) -> T:
    for attempt in range(max_retries):
        try:
            return func()
        except exceptions as e:
            if attempt == max_retries - 1:
                raise
            delay = min(base_delay * (exponential_base ** attempt), max_delay)
            logger.warning(f"Attempt {attempt + 1} failed: {e}. Retrying in {delay:.2f}s")
            time.sleep(delay)
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_web.py::test_retry_with_exponential_backoff -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/utils/web.py tests/test_web.py
git commit -m "feat: add retry logic with exponential backoff"
```

---

### Task 3: Database API Error Handling Uniformity

**Files:**
- Modify: `drugdiscovery/databases/chembl.py`
- Modify: `drugdiscovery/databases/zinc22.py`
- Modify: `drugdiscovery/databases/opentargets.py`
- Test: `tests/test_chembl.py`, `tests/test_zinc22.py`

**Step 1: Create base API client with error handling**

```python
# drugdiscovery/databases/base.py
from abc import ABC, abstractmethod
from typing import Optional
from drugdiscovery.utils.web import CircuitBreaker, retry_with_backoff

class BaseAPIClient(ABC):
    def __init__(self, base_url: str, timeout: int = 30):
        self.base_url = base_url
        self.timeout = timeout
        self.circuit_breaker = CircuitBreaker(failures=3, timeout=60)
    
    @abstractmethod
    def fetch_data(self, query: dict) -> list[dict]:
        pass
    
    def safe_fetch(self, query: dict, default: list = None) -> list:
        default = default or []
        try:
            return self.circuit_breaker.call(self.fetch_data, query)
        except Exception as e:
            logger.warning(f"API fetch failed: {e}")
            return default
```

**Step 2: Refactor ChEMBL client**

```python
# Update drugdiscovery/databases/chembl.py
from drugdiscovery.databases.base import BaseAPIClient

class ChEMBLClient(BaseAPIClient):
    def __init__(self):
        super().__init__("https://www.ebi.ac.uk/chembl/api/data")
    
    def fetch_data(self, query: dict) -> list[dict]:
        # Existing implementation wrapped with error handling
        endpoint = query.get("endpoint", "activity")
        # ... existing code
```

**Step 3: Run tests to verify**

Run: `pytest tests/test_chembl.py tests/test_zinc22.py -v`
Expected: PASS (with graceful fallback)

**Step 4: Commit**

```bash
git add drugdiscovery/databases/
git commit -m "refactor: uniform API error handling with circuit breaker"
```

---

## Phase 2: Scoring & Ranking Improvements

### Task 4: Add Ensemble Scoring Methods

**Files:**
- Modify: `drugdiscovery/modules/scoring.py`
- Test: `tests/test_scoring.py`

**Step 1: Add failing test for ensemble scoring**

```python
def test_ensemble_scoring_weights():
    candidate = create_test_candidate()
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
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_scoring.py::test_ensemble_scoring_weights -v`
Expected: FAIL

**Step 3: Implement ensemble scoring**

```python
def compute_ensemble_score(candidate: Candidate, config: PipelineConfig) -> float:
    weights = config.scoring_weights
    
    scores = []
    if candidate.binding_score is not None:
        scores.append(("binding_energy", weights.get("binding_energy", 0), candidate.binding_score))
    if candidate.selectivity_score is not None:
        scores.append(("selectivity", weights.get("selectivity", 0), candidate.selectivity_score))
    if candidate.admet_score is not None:
        scores.append(("admet", weights.get("admet_aggregate", 0), candidate.admet_score))
    if candidate.perturbation_score is not None:
        scores.append(("perturbation", weights.get("perturbation", 0), candidate.perturbation_score))
    
    total_score = sum(normalize_score(s[2]) * s[1] for s in scores)
    total_weight = sum(s[1] for s in scores)
    
    return total_score / total_weight if total_weight > 0 else 0.0

def normalize_score(score: float) -> float:
    """Normalize scores to 0-1 range"""
    return max(0.0, min(1.0, score))
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_scoring.py::test_ensemble_scoring_weights -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/modules/scoring.py tests/test_scoring.py
git commit -m "feat: add ensemble scoring with configurable weights"
```

---

### Task 5: Add Diversity Scoring for Candidate Selection

**Files:**
- Modify: `drugdiscovery/modules/scoring.py`
- Test: `tests/test_scoring.py`

**Step 1: Add failing test for diversity scoring**

```python
def test_diversity_scoring():
    candidates = [
        create_candidate(smiles="CCO", source="library"),
        create_candidate(smiles="CCO", source="de_novo"),
        create_candidate(smiles="CCN", source="de_novo"),
    ]
    diversity_scores = compute_diversity_scores(candidates)
    assert len(diversity_scores) == 3
    assert diversity_scores[0]["diversity_score"] < diversity_scores[2]["diversity_score"]
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_scoring.py::test_diversity_scoring -v`
Expected: FAIL

**Step 3: Implement diversity scoring using Tanimoto similarity**

```python
from rdkit import Chem
from rdkit import DataStructs

def compute_diversity_scores(candidates: list[Candidate]) -> list[dict]:
    """Compute diversity scores based on molecular similarity."""
    smiles_list = [c.smiles for c in candidates if c.smiles]
    mols = [Chem.MolFromSmiles(s) for s in smiles_list]
    mols = [m for m in mols if m is not None]
    
    n = len(mols)
    if n < 2:
        return [{"candidate_id": c.candidate_id, "diversity_score": 1.0} for c in candidates]
    
    fps = [Chem.RDKFingerprint(m) for m in mols]
    results = []
    
    for i, c in enumerate(candidates):
        if c.smiles is None:
            results.append({"candidate_id": c.candidate_id, "diversity_score": 0.0})
            continue
        
        similarities = []
        for j, fp in enumerate(fps):
            if i != j:
                sim = DataStructs.TanimotoSimilarity(fps[i], fp)
                similarities.append(sim)
        
        avg_sim = sum(similarities) / len(similarities) if similarities else 0
        diversity = 1.0 - avg_sim
        results.append({"candidate_id": c.candidate_id, "diversity_score": diversity})
    
    return results
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_scoring.py::test_diversity_scoring -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/modules/scoring.py tests/test_scoring.py
git commit -m "feat: add Tanimoto diversity scoring for candidate selection"
```

---

## Phase 3: ADMET Enhancement

### Task 6: Local ADMET Computation Enhancement

**Files:**
- Modify: `drugdiscovery/modules/admet.py`
- Test: `tests/test_admet.py`

**Step 1: Add failing test for enhanced local ADMET**

```python
def test_local_admet_comprehensive():
    candidate = Candidate(
        candidate_id="test_001",
        smiles="CC(=O)OC1=CC=CC=C1C(=O)O",
        modality=Modality.SMALL_MOLECULE
    )
    profile = compute_local_admet(candidate)
    
    assert "lipinski_violations" in profile
    assert "logp" in profile
    assert "tpsa" in profile
    assert "num_rotatable_bonds" in profile
    assert profile["logp"] is not None
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_admet.py::test_local_admet_comprehensive -v`
Expected: FAIL

**Step 3: Implement comprehensive local ADMET**

```python
from rdkit import Chem
from rdkit.Chem import Descriptors, Lipinski, QED

def compute_local_admet(candidate: Candidate) -> dict:
    mol = Chem.MolFromSmiles(candidate.smiles)
    if mol is None:
        return {"error": "Invalid SMILES"}
    
    profile = {
        "logp": Descriptors.MolLogP(mol),
        "tpsa": Descriptors.TPSA(mol),
        "num_h_donors": Lipinski.NumHDonors(mol),
        "num_h_acceptors": Lipinski.NumHAcceptors(mol),
        "num_rotatable_bonds": Lipinski.NumRotatableBonds(mol),
        "num_aromatic_rings": Lipinski.NumAromaticRings(mol),
        "num_heavy_atoms": Descriptors.HeavyAtomCount(mol),
        "molecular_weight": Descriptors.MolWt(mol),
        "qed": QED.qed(mol),
        "lipinski_violations": count_lipinski_violations(mol),
    }
    
    return profile

def count_lipinski_violations(mol) -> int:
    violations = 0
    if Descriptors.MolWt(mol) > 500:
        violations += 1
    if Descriptors.MolLogP(mol) > 5:
        violations += 1
    if Lipinski.NumHDonors(mol) > 5:
        violations += 1
    if Lipinski.NumHAcceptors(mol) > 10:
        violations += 1
    return violations
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_admet.py::test_local_admet_comprehensive -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/modules/admet.py tests/test_admet.py
git commit -m "feat: enhance local ADMET computation with RDKit"
```

---

### Task 7: ADMETlab 3.0 API Resilience

**Files:**
- Modify: `drugdiscovery/tools/admetlab3.py`
- Test: `tests/test_admetlab3.py`

**Step 1: Add test for API fallback**

```python
def test_admetlab3_fallback_on_failure():
    client = ADMETLab3Client()
    result = client.predict("CCO", fallback=True)
    
    assert result is not None
    assert "error" not in result or "fallback" in result
```

**Step 2: Run test to verify current behavior**

Run: `pytest tests/test_admetlab3.py::test_admetlab3_fallback_on_failure -v`
Expected: May fail if API unavailable

**Step 3: Enhance API client with better fallback**

```python
class ADMETLab3Client:
    def __init__(self, api_url: str = None, timeout: int = 60):
        self.api_url = api_url or "https://admetlab3.scbdd.com/api"
        self.timeout = timeout
        self.circuit_breaker = CircuitBreaker(failures=3, timeout=120)
    
    def predict(self, smiles: str, fallback: bool = True) -> dict:
        try:
            return self.circuit_breaker.call(self._call_api, smiles)
        except Exception as e:
            if fallback:
                logger.warning(f"ADMETlab3 API failed: {e}, using local computation")
                return self._local_fallback(smiles)
            raise
    
    def _local_fallback(self, smiles: str) -> dict:
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            return {"error": "Invalid SMILES", "source": "local_fallback"}
        
        return {
            "Caco2": Descriptors.MolLogP(mol) / 5,  # Approximate
            "Lipinsky": 1 if count_lipinski_violations(mol) == 0 else 0,
            "Source": "local_fallback",
        }
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_admetlab3.py::test_admetlab3_fallback_on_failure -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/tools/admetlab3.py tests/test_admetlab3.py
git commit -m "feat: enhance ADMETlab3 with circuit breaker and local fallback"
```

---

## Phase 4: De Novo Design Enhancements

### Task 8: Add Structure-Based De Novo Generation

**Files:**
- Create: `drugdiscovery/modules/de_novo_structure_based.py`
- Test: `tests/test_de_novo_sm.py`

**Step 1: Add failing test for structure-based generation**

```python
def test_structure_based_de_novo():
    target = TargetProfile(
        gene_name="EGFR",
        uniprot_id="P00533",
        sequence="MVLSPADKTNVKAAWGKVGAHAGEYGAEAL...",
        binding_pockets=[{"id": "pocket1", "center": (10.5, 20.3, 15.7)}]
    )
    candidates = generate_structure_based(target, num_candidates=50)
    assert len(candidates) >= 10
    assert all(c.smiles is not None for c in candidates)
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_de_novo_sm.py::test_structure_based_de_novo -v`
Expected: FAIL

**Step 3: Implement structure-based de novo**

```python
from rdkit.Chem import AllChem, Descriptors
from rdkit import DataStructs

def generate_structure_based(
    target: TargetProfile,
    num_candidates: int = 100,
    fragment_library: list = None
) -> list[Candidate]:
    """Generate molecules based on target pocket geometry."""
    if fragment_library is None:
        fragment_library = get_default_fragments()
    
    candidates = []
    pocket_center = target.binding_pockets[0]["center"] if target.binding_pockets else None
    
    for _ in range(num_candidates):
        fragment = random.choice(fragment_library)
        candidate = optimize_fragment_for_pocket(fragment, pocket_center)
        if candidate:
            candidates.append(candidate)
    
    return candidates

def get_default_fragments() -> list[str]:
    """Common drug-like fragments from BRICS decomposition."""
    return [
        "c1ccccc1",  # phenyl
        "CC",  # ethyl
        "CC(C)C",  # isopropyl
        "c1ccncc1",  # pyridine
        "OCCO",  # ethylene glycol
        "CC(=O)O",  # acetic acid
        "c1ccc2ccccc2c1",  # naphthalene
    ]
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_de_novo_sm.py::test_structure_based_de_novo -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/modules/de_novo_structure_based.py tests/test_de_novo_sm.py
git commit -m "feat: add structure-based de novo molecule generation"
```

---

### Task 9: Peptide Generation with AI Model Fallbacks

**Files:**
- Modify: `drugdiscovery/modules/de_novo_peptide.py`
- Test: `tests/test_de_novo_peptide.py`

**Step 1: Add failing test for peptide fallback**

```python
def test_peptide_generation_with_fallback():
    config = PipelineConfig(
        modality=Modality.PEPTIDE,
        target=TargetProfile(gene_name="GLP1R", sequence="...")
    )
    candidates = generate_peptides_with_fallback(config, target)
    assert len(candidates) > 0
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_de_novo_peptide.py::test_peptide_generation_with_fallback -v`
Expected: FAIL or TIMEOUT

**Step 3: Implement fallback chain**

```python
def generate_peptides_with_fallback(
    config: PipelineConfig,
    target: TargetProfile
) -> list[Candidate]:
    """Try AI models first, fall back to template-based if unavailable."""
    
    # Try PepMLM first
    try:
        return try_pepmlm(config, target)
    except Exception as e:
        logger.warning(f"PepMLM failed: {e}")
    
    # Try DiffPepBuilder
    try:
        return try_diffpepbuilder(config, target)
    except Exception as e:
        logger.warning(f"DiffPepBuilder failed: {e}")
    
    # Fall back to template-based generation
    return generate_template_peptides(target)

def generate_template_peptides(target: TargetProfile) -> list[Candidate]:
    """Template-based peptide generation as final fallback."""
    templates = get_peptide_templates(target.mode)
    candidates = []
    
    for i, template in enumerate(templates):
        candidate = Candidate(
            candidate_id=f"template_{i}",
            sequence=template,
            modality=Modality.PEPTIDE,
            source="template"
        )
        candidates.append(candidate)
    
    return candidates
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_de_novo_peptide.py::test_peptide_generation_with_fallback -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/modules/de_novo_peptide.py tests/test_de_novo_peptide.py
git commit -m "feat: add fallback chain for peptide generation"
```

---

## Phase 5: Performance Optimization

### Task 10: Parallel Database Screening

**Files:**
- Modify: `drugdiscovery/modules/library_screening.py`
- Test: `tests/test_library_screening.py`

**Step 1: Add failing test for parallel screening**

```python
@pytest.mark.asyncio
async def test_parallel_library_screening():
    clients = [ChEMBLClient(), ZINC22Client(), OpenTargetsClient()]
    results = await screen_databases_parallel(clients, target)
    assert len(results) > 0
    assert all(isinstance(r, list) for r in results)
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_library_screening.py::test_parallel_library_screening -v`
Expected: FAIL

**Step 3: Implement parallel screening**

```python
import asyncio
from concurrent.futures import ThreadPoolExecutor

def screen_databases_parallel(
    clients: list[BaseAPIClient],
    target: TargetProfile,
    max_workers: int = 4
) -> list[list[Candidate]]:
    """Screen multiple databases in parallel."""
    
    def fetch_client(client, target):
        return client.safe_fetch({"target": target.gene_name})
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(fetch_client, c, target) for c in clients]
        results = [f.result() for f in futures]
    
    return results
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_library_screening.py::test_parallel_library_screening -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/modules/library_screening.py tests/test_library_screening.py
git commit -m "feat: add parallel database screening"
```

---

### Task 11: Caching for Expensive Computations

**Files:**
- Create: `drugdiscovery/utils/cache.py`
- Modify: `drugdiscovery/modules/structure_pred.py`
- Test: `tests/test_cache.py`

**Step 1: Add failing test for caching**

```python
def test_structure_cache():
    cache = DiskCache("data/cache")
    cache.set("key1", {"data": "value"})
    result = cache.get("key1")
    assert result == {"data": "value"}
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_cache.py::test_structure_cache -v`
Expected: FAIL

**Step 3: Implement disk cache**

```python
import pickle
import hashlib
from pathlib import Path

class DiskCache:
    def __init__(self, cache_dir: str = "data/cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
    
    def _get_path(self, key: str) -> Path:
        h = hashlib.md5(key.encode()).hexdigest()
        return self.cache_dir / f"{h}.pkl"
    
    def get(self, key: str, default=None):
        path = self._get_path(key)
        if path.exists():
            with open(path, "rb") as f:
                return pickle.load(f)
        return default
    
    def set(self, key: str, value):
        path = self._get_path(key)
        with open(path, "wb") as f:
            pickle.dump(value, f)
    
    def clear(self):
        for p in self.cache_dir.glob("*.pkl"):
            p.unlink()
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_cache.py::test_structure_cache -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/utils/cache.py tests/test_cache.py
git commit -m "feat: add disk cache for expensive computations"
```

---

## Phase 6: Testing & Quality Assurance

### Task 12: Integration Test for Full Pipeline

**Files:**
- Create: `tests/integration/test_full_pipeline.py`

**Step 1: Add integration test**

```python
import pytest
from drugdiscovery.pipeline import run_pipeline
from drugdiscovery.types import PipelineConfig, Modality

@pytest.mark.integration
def test_full_pipeline_egfr_antagonist():
    config = PipelineConfig(
        target="EGFR",
        modality=Modality.SMALL_MOLECULE,
        mode="antagonist",
        top_n=5,
    )
    result_dir = run_pipeline(config)
    
    assert result_dir.exists()
    assert (result_dir / "scoring" / "top_5_candidates.csv").exists()
    assert (result_dir / "report" / "final_report.html").exists()
```

**Step 2: Run integration test**

Run: `pytest tests/integration/test_full_pipeline.py -v`
Expected: PASS (or FAIL with clear error message)

**Step 3: Fix any integration issues**

Debug and fix any module integration issues found during test run.

**Step 4: Commit**

```bash
git add tests/integration/test_full_pipeline.py
git commit -m "test: add integration test for full pipeline"
```

---

### Task 13: Performance Benchmarking

**Files:**
- Create: `tests/benchmark/test_performance.py`

**Step 1: Add benchmark test**

```python
import time
import pytest

def benchmark_scoring(benchmark):
    candidates = create_test_candidates(100)
    result = benchmark(score_candidates, candidates, config)
    assert result is not None
```

**Step 2: Run benchmark**

Run: `pytest tests/benchmark/test_performance.py --benchmark-only`
Expected: Shows timing for each operation

**Step 3: Commit**

```bash
git add tests/benchmark/test_performance.py
git commit -m "test: add performance benchmarks"
```

---

## Phase 7: Documentation & Reporting

### Task 14: Enhanced HTML Report

**Files:**
- Modify: `drugdiscovery/modules/reporting.py`

**Step 1: Add failing test for enhanced report**

```python
def test_enhanced_html_report():
    candidates = create_test_candidates(20)
    report_path = generate_enhanced_report(candidates, target, output_dir)
    assert report_path.exists()
    
    html = report_path.read_text()
    assert "Plotly" in html or "Chart.js" in html
    assert "diversity" in html.lower()
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_reporting.py::test_enhanced_html_report -v`
Expected: FAIL

**Step 3: Implement enhanced report**

```python
def generate_enhanced_report(
    candidates: list[Candidate],
    target: TargetProfile,
    output_dir: Path
) -> Path:
    html_path = output_dir / "final_report.html"
    
    template = get_report_template()
    
    # Add interactive charts
    charts = {
        "score_distribution": create_score_chart(candidates),
        "admet_radar": create_admet_radar(candidates),
        "diversity_dendrogram": create_diversity_dendrogram(candidates),
        "similarity_heatmap": create_similarity_heatmap(candidates),
    }
    
    html = template.render(
        target=target,
        candidates=candidates,
        charts=charts,
        plotly_available=True,
    )
    
    html_path.write_text(html)
    return html_path
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_reporting.py::test_enhanced_html_report -v`
Expected: PASS

**Step 5: Commit**

```bash
git add drugdiscovery/modules/reporting.py tests/test_reporting.py
git commit -m "feat: enhance HTML report with interactive charts"
```

---

### Task 15: Auto-Documentation Generation

**Files:**
- Create: `docs/api/autodoc.py`

**Step 1: Create documentation script**

```python
"""Auto-generate API documentation from docstrings."""
from pathlib import Path
import re

def generate_api_docs():
    output = Path("docs/api.md")
    modules = Path("drugdiscovery").rglob("*.py")
    
    docs = ["# API Documentation\n"]
    
    for module in modules:
        if "__init__" in module.name:
            continue
        module_docs = extract_module_docs(module)
        if module_docs:
            docs.append(module_docs)
    
    output.write_text("\n\n".join(docs))

def extract_module_docs(module: Path) -> str:
    content = module.read_text()
    # Extract docstrings and function signatures
    # Generate markdown documentation
    pass
```

**Step 2: Generate docs**

Run: `python docs/api/autodoc.py`

**Step 3: Commit**

```bash
git add docs/api/
git commit -m "docs: add auto-generated API documentation"
```

---

## Summary of Tasks

| Phase | Task | Description |
|-------|------|-------------|
| 1 | 1-3 | API Reliability: Circuit breaker, retry logic, uniform error handling |
| 2 | 4-5 | Scoring: Ensemble methods, diversity scoring |
| 3 | 6-7 | ADMET: Local computation, API resilience |
| 4 | 8-9 | De Novo: Structure-based generation, AI fallbacks |
| 5 | 10-11 | Performance: Parallel screening, caching |
| 6 | 12-13 | Testing: Integration tests, benchmarks |
| 7 | 14-15 | Documentation: Enhanced reports, auto-docs |

**Total: 15 tasks**

---

## Execution Choice

**Plan complete and saved to `docs/plans/2026-03-03-drug-discovery-pipeline-enhancement.md`. Two execution options:**

**1. Subagent-Driven (this session)** - I dispatch fresh subagent per task, review between tasks, fast iteration

**2. Parallel Session (separate)** - Open new session with executing-plans, batch execution with checkpoints

**Which approach?**
