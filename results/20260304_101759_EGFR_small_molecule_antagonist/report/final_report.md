# Drug Discovery Pipeline Report

**Generated:** 2026-03-04 10:19:25

## Target Profile

| Property | Value |
|----------|-------|
| Gene | EGFR |
| UniProt | P00533 |
| Organism | Homo sapiens |
| Protein | Epidermal growth factor receptor |
| Length | 1210 aa |
| Tissue | systemic |
| Binding Pockets | 6 |
| Anti-targets | 19 |

## Pipeline Configuration

| Parameter | Value |
|-----------|-------|
| Modality | small_molecule |
| Mode of Action | antagonist |
| Device | cpu |
| Top N | 5 |

## Scoring Methodology

| Component | Weight |
|-----------|--------|
| binding_energy | 0.30 |
| selectivity | 0.20 |
| drug_likeness | 0.10 |
| admet_aggregate | 0.15 |
| moa_consistency | 0.10 |
| perturbation | 0.15 |

## Top Candidates

| Rank | ID | Name | Type | Source | Score | Drug-likeness | ADMET | Delivery |
|------|-----|------|------|--------|-------|---------------|-------|----------|
| 1 | BRICS_00017 |  | de_novo | brics_recombination | 0.5064 | 1.00 | 0.92 | Oral |
| 2 | BRICS_00016 |  | de_novo | brics_recombination | 0.5019 | 1.00 | 0.89 | Oral |
| 3 | BRICS_00018 |  | de_novo | brics_recombination | 0.5019 | 1.00 | 0.89 | Oral |
| 4 | BRICS_00021 |  | de_novo | brics_recombination | 0.5019 | 1.00 | 0.89 | Oral |
| 5 | BRICS_00022 |  | de_novo | brics_recombination | 0.5019 | 1.00 | 0.89 | Oral |

## Detailed Candidate Profiles

### BRICS_00017 (Rank 1)

- **Type:** de_novo (brics_recombination)
- **Modality:** small_molecule
- **SMILES:** `c1sc(NC2=NCCN2)nc1NC1=NCCN1`
- **MW:** 251.1 Da
- **Net Charge (pH 7.4):** +0.0
- **GRAVY:** 0.000
- **Composite Score:** 0.5064
- **Binding Score:** 0.0000
- **Selectivity:** 0.6000
- **Drug-likeness:** 1.00
- **ADMET Score:** 0.92 (flags: 0)
- **Delivery:** Oral
- **MOA:** unknown
- **SA Score:** 3.4
- **Perturbation Score:** 0.654
- **CMAP Match:** erlotinib

### BRICS_00016 (Rank 2)

- **Type:** de_novo (brics_recombination)
- **Modality:** small_molecule
- **SMILES:** `COc1nc(NC2=NCCN2)cs1`
- **MW:** 198.1 Da
- **Net Charge (pH 7.4):** +0.0
- **GRAVY:** 0.000
- **Composite Score:** 0.5019
- **Binding Score:** 0.0000
- **Selectivity:** 0.6000
- **Drug-likeness:** 1.00
- **ADMET Score:** 0.89 (flags: 0)
- **Delivery:** Oral
- **MOA:** unknown
- **SA Score:** 3.4
- **Perturbation Score:** 0.654
- **CMAP Match:** erlotinib

### BRICS_00018 (Rank 3)

- **Type:** de_novo (brics_recombination)
- **Modality:** small_molecule
- **SMILES:** `Oc1ccc(-c2nc(NC3=NCCN3)cs2)cc1O`
- **MW:** 276.1 Da
- **Net Charge (pH 7.4):** +0.0
- **GRAVY:** 0.000
- **Composite Score:** 0.5019
- **Binding Score:** 0.0000
- **Selectivity:** 0.6000
- **Drug-likeness:** 1.00
- **ADMET Score:** 0.89 (flags: 0)
- **Delivery:** Oral
- **MOA:** unknown
- **SA Score:** 2.9
- **Perturbation Score:** 0.654
- **CMAP Match:** erlotinib

### BRICS_00021 (Rank 4)

- **Type:** de_novo (brics_recombination)
- **Modality:** small_molecule
- **SMILES:** `Oc1ccc(-c2nc(NC3=NCCN3)cs2)cc1`
- **MW:** 260.1 Da
- **Net Charge (pH 7.4):** +0.0
- **GRAVY:** 0.000
- **Composite Score:** 0.5019
- **Binding Score:** 0.0000
- **Selectivity:** 0.6000
- **Drug-likeness:** 1.00
- **ADMET Score:** 0.89 (flags: 0)
- **Delivery:** Oral
- **MOA:** unknown
- **SA Score:** 2.7
- **Perturbation Score:** 0.654
- **CMAP Match:** erlotinib

### BRICS_00022 (Rank 5)

- **Type:** de_novo (brics_recombination)
- **Modality:** small_molecule
- **SMILES:** `c1cc(-c2nc(NC3=NCCN3)cs2)ccn1`
- **MW:** 245.1 Da
- **Net Charge (pH 7.4):** +0.0
- **GRAVY:** 0.000
- **Composite Score:** 0.5019
- **Binding Score:** 0.0000
- **Selectivity:** 0.6000
- **Drug-likeness:** 1.00
- **ADMET Score:** 0.89 (flags: 0)
- **Delivery:** Oral
- **MOA:** unknown
- **SA Score:** 2.8
- **Perturbation Score:** 0.654
- **CMAP Match:** erlotinib


## Perturbation Biology Analysis

| ID | CMAP Score | CMAP Match | Network Effect | Disease Reversal | Perturbation |
|----|-----------|------------|----------------|------------------|-------------|
| BRICS_00017 | 0.650 | erlotinib | 1.000 | 0.500 | 0.654 |
| BRICS_00016 | 0.650 | erlotinib | 1.000 | 0.500 | 0.654 |
| BRICS_00018 | 0.650 | erlotinib | 1.000 | 0.500 | 0.654 |
| BRICS_00021 | 0.650 | erlotinib | 1.000 | 0.500 | 0.654 |
| BRICS_00022 | 0.650 | erlotinib | 1.000 | 0.500 | 0.654 |

## Synthetic Accessibility

| ID | SA Score | Interpretation |
|----|----------|----------------|
| BRICS_00017 | 3.4 | Moderate |
| BRICS_00016 | 3.4 | Moderate |
| BRICS_00018 | 2.9 | Easy to synthesize |
| BRICS_00021 | 2.7 | Easy to synthesize |
| BRICS_00022 | 2.8 | Easy to synthesize |

## Database Source Breakdown

| Source | Count | Percentage |
|--------|-------|------------|
| brics_recombination | 15 | 100.0% |

## Pipeline Statistics

| Metric | Value |
|--------|-------|
| Total candidates | 15 |
| Library hits | 0 |
| De novo generated | 5 |
| Modified variants | 10 |
| Database sources | 1 |
| Mean composite score | 0.4374 |
| Mean ADMET score | 0.8980 |
| Mean SA score | 3.0 |
| Candidates with 0 ADMET flags | 15 |

## Experimental Validation Recommendations

### Tier 1: Immediate Testing (Rank 1-5)

- **BRICS_00017**: Oral delivery, composite=0.5064
- **BRICS_00016**: Oral delivery, composite=0.5019
- **BRICS_00018**: Oral delivery, composite=0.5019
- **BRICS_00021**: Oral delivery, composite=0.5019
- **BRICS_00022**: Oral delivery, composite=0.5019

### Tier 2: Secondary Testing (Rank 6-15)


### Tier 3: Backup Pool (Rank 16+)

Remaining 0 candidates available in executive_summary.csv

---
*Generated by Drug Discovery Pipeline v0.1.0*