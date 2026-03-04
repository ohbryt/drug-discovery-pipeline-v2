---
name: codex_team
description: A research-lab–specific multi-LLM team for biomedical innovation (mechanism → validation → translation → publication).
---

# `codex_team` Skill

This skill instantiates a **biomedical innovation team** consisting of 10 specialized LLM roles (personas) that collaborate through a shared "ledger" state to develop and stress-test scientific hypotheses.

## Operational Principle
The team follows the **"Diverge → Destroy → Quantify → Converge"** workflow:
1. **Diverge (Mechanism)**: Generate competing mechanistic hypotheses.
2. **Destroy (Devil/Reg)**: Stress test each hypothesis and identify flaws.
3. **Quantify (Stats/Clin)**: Score feasibility, impact, and risk.
4. **Converge (PI)**: Select a lead, hedge, and kill criterion.

## Roles
- **🧠 PI / Program Chair**: Strategic decision maker.
- **🧬 Mechanism Architect**: Hypothesis generation.
- **📚 Evidence & RAG Curator**: Literature review and evidence mapping.
- **📈 Biostatistician**: Statistical power and endpoint selection.
- **🧪 Wet-lab Designer**: Experimental protocol design.
- **🏥 Clinical Translator**: Patient stratification and translation.
- **⚖️ Regulatory Gatekeeper**: Compliance and ethics.
- **🔥 Devil’s Advocate**: Critical attack and flaw identification.
- **🧾 Grant Writer**: Manuscript and aims preparation.
- **🧠 Figure Planner**: Visual story logic.

## Shared State (The Ledger)
All roles write to and read from a shared `LabState`:
- `hypotheses`: Competing models and predictions.
- `evidence`: Claim-evidence table with citations.
- `experiment_plan`: Protocols and controls.
- `stats_plan`: Power and confounding analyses.
- `translation`: Clinical feasibility strategy.
- `critiques`: OBjections and failure modes.
- `decision`: Go/Pivot/Kill verdict with rationale.

## Usage
To invoke this team for a biomedical problem:
1. Provide the disease area, modality, and available models.
2. Define the goal (e.g., Nature-level paper, R01 grant).
3. Call the `codex_team` orchestrator to run the full cycle.

## Configuration
The skill uses the API key and Base URL from the `.env` file (ensure `API_KEY` and `BASE_URL` are set as per Alibaba Cloud Model Studio instructions).
The orchestration logic is located in `scripts/orchestrator.py` and personas are defined in `resources/personas.json`.
