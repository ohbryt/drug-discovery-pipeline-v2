# Drug Discovery Pipeline Report

**Generated:** 2026-03-04 10:10:44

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
| 1 | BRICS_00009 |  | de_novo | brics_recombination | 0.5019 | 1.00 | 0.89 | Oral |
| 2 | BRICS_00010 |  | de_novo | brics_recombination | 0.5019 | 1.00 | 0.89 | Oral |
| 3 | BRICS_00013 |  | de_novo | brics_recombination | 0.5019 | 1.00 | 0.89 | Oral |
| 4 | BRICS_00014 |  | de_novo | brics_recombination | 0.5019 | 1.00 | 0.89 | Oral |
| 5 | BRICS_00016 |  | de_novo | brics_recombination | 0.5019 | 1.00 | 0.89 | Oral |

## Detailed Candidate Profiles

### BRICS_00009 (Rank 1)

- **Type:** de_novo (brics_recombination)
- **Modality:** small_molecule
- **SMILES:** `O=S(Cn1ccnc1)c1nc2cc(-c3ccccn3)ccc2[nH]1`
- **MW:** 323.1 Da
- **Net Charge (pH 7.4):** +0.0
- **GRAVY:** 0.000
- **Composite Score:** 0.5019
- **Binding Score:** 0.0000
- **Selectivity:** 0.6000
- **Drug-likeness:** 1.00
- **ADMET Score:** 0.89 (flags: 0)
- **Delivery:** Oral
- **MOA:** unknown
- **SA Score:** 3.3
- **Perturbation Score:** 0.654
- **CMAP Match:** erlotinib

### BRICS_00010 (Rank 2)

- **Type:** de_novo (brics_recombination)
- **Modality:** small_molecule
- **SMILES:** `O=S(Cn1ccnc1)c1nc2cc(-c3ccco3)ccc2[nH]1`
- **MW:** 312.1 Da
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

### BRICS_00013 (Rank 3)

- **Type:** de_novo (brics_recombination)
- **Modality:** small_molecule
- **SMILES:** `CC(C)(C)c1ccc2[nH]c(S(=O)Cn3ccnc3)nc2c1`
- **MW:** 302.1 Da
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

### BRICS_00014 (Rank 4)

- **Type:** de_novo (brics_recombination)
- **Modality:** small_molecule
- **SMILES:** `CC(C)Cc1ccc2[nH]c(S(=O)Cn3ccnc3)nc2c1`
- **MW:** 302.1 Da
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

### BRICS_00016 (Rank 5)

- **Type:** de_novo (brics_recombination)
- **Modality:** small_molecule
- **SMILES:** `O=S(Cn1ccnc1)c1nc2cc(-n3ccnc3)ccc2[nH]1`
- **MW:** 312.1 Da
- **Net Charge (pH 7.4):** +0.0
- **GRAVY:** 0.000
- **Composite Score:** 0.5019
- **Binding Score:** 0.0000
- **Selectivity:** 0.6000
- **Drug-likeness:** 1.00
- **ADMET Score:** 0.89 (flags: 0)
- **Delivery:** Oral
- **MOA:** unknown
- **SA Score:** 3.5
- **Perturbation Score:** 0.654
- **CMAP Match:** erlotinib


## Perturbation Biology Analysis

| ID | CMAP Score | CMAP Match | Network Effect | Disease Reversal | Perturbation |
|----|-----------|------------|----------------|------------------|-------------|
| BRICS_00009 | 0.650 | erlotinib | 1.000 | 0.500 | 0.654 |
| BRICS_00010 | 0.650 | erlotinib | 1.000 | 0.500 | 0.654 |
| BRICS_00013 | 0.650 | erlotinib | 1.000 | 0.500 | 0.654 |
| BRICS_00014 | 0.650 | erlotinib | 1.000 | 0.500 | 0.654 |
| BRICS_00016 | 0.650 | erlotinib | 1.000 | 0.500 | 0.654 |

## Synthetic Accessibility

| ID | SA Score | Interpretation |
|----|----------|----------------|
| BRICS_00009 | 3.3 | Moderate |
| BRICS_00010 | 3.4 | Moderate |
| BRICS_00013 | 3.4 | Moderate |
| BRICS_00014 | 3.4 | Moderate |
| BRICS_00016 | 3.5 | Moderate |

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
| Mean composite score | 0.4365 |
| Mean ADMET score | 0.8920 |
| Mean SA score | 3.4 |
| Candidates with 0 ADMET flags | 15 |

## Experimental Validation Recommendations

### Tier 1: Immediate Testing (Rank 1-5)

- **BRICS_00009**: Oral delivery, composite=0.5019
- **BRICS_00010**: Oral delivery, composite=0.5019
- **BRICS_00013**: Oral delivery, composite=0.5019
- **BRICS_00014**: Oral delivery, composite=0.5019
- **BRICS_00016**: Oral delivery, composite=0.5019

### Tier 2: Secondary Testing (Rank 6-15)


### Tier 3: Backup Pool (Rank 16+)

Remaining 0 candidates available in executive_summary.csv

---
*Generated by Drug Discovery Pipeline v0.1.0*