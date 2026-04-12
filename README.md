# MIRA Research — Structured Dissipation for Human-LLM Cognition

A research programme studying how human-LLM couples can correct themselves through structured entropy dissipation — destroying what doesn't hold rather than accumulating what sounds good.

## Quick Start

```bash
# Proxy 4 diagnostic (no GPU)
python tools/omega_formal.py proxy4 paper_section1.txt paper_section2.txt

# Formal measurement (GPU required)
python tools/omega_formal.py measure input.txt output.txt

# Demo
python tools/omega_formal.py demo
```

## Repository Architecture

```
mira-research/
│
├── papers/                          # The 6 research papers
│   │
│   ├── 01-logos/                    # The corrective protocol
│   │   ├── LOGOS_Cyclic_Architecture_v6.pdf
│   │   └── LOGOS_Cyclic_Architecture_v6.md
│   │
│   ├── 02-lexical-coherence/        # The lightweight diagnostic
│   │   ├── Lexical_Field_Coherence_v2.pdf
│   │   └── Lexical_Field_Coherence_v2.md
│   │
│   ├── 03-quintilian-grid/          # The 7-dimension analysis
│   │   ├── Quintilian_Grid_v3.pdf
│   │   └── Quintilian_Grid_v3.md
│   │
│   ├── 04-mira-biological/          # The biological framework
│   │   ├── MIRA_Biological_Framework_v5.pdf
│   │   └── MIRA_Biological_Framework_v5.md
│   │
│   ├── 05-qdcb/                     # The physics conjecture
│   │   ├── QDCB_Framework_v8.pdf
│   │   └── QDCB_Framework_v8.md
│   │
│   └── 06-landauer-bridge/          # The theorem
│       ├── Semantic_Clausius_Bound.pdf
│       └── Semantic_Clausius_Bound.md
│
├── tools/                           # Measurement instruments
│   ├── omega_formal.py              # A = δ×σ + theorem + SABBAT
│   ├── proxy4_tool.py               # 7-dim coherence diagnostic
│   └── proxy4_watch.py              # Live conversation monitor
│
├── notebooks/                       # Reproducible experiments
│   ├── 01_validate_A_delta_sigma.ipynb
│   ├── 02_falsification_pubmed.ipynb
│   ├── 03_innovation_delta.ipynb
│   ├── 04_sabbat_test.ipynb
│   └── 05_pantheon_cycles.ipynb
│
├── data/
│   └── results/                     # Raw experimental outputs
│       ├── omega_N29.json
│       ├── pubmed_200.json
│       ├── innovation_26.json
│       └── sabbat_cycle.json
│
├── LICENSE                          # All Rights Reserved
└── README.md                        # This file
```

## The Papers

Read them in this order:

### 1. LOGOS: Cyclic Corrective Architecture for Human-LLM Cognition
**`papers/01-logos/`** — arXiv: cs.AI

The core protocol. A 12-function analytical pipeline (LOGOS) and a 7-station cognitive cycle (PANTHÉON) that replace reactive guardrails with structured entropy dissipation. What doesn't survive verification is destroyed, not hidden. Includes SABBAT (irreversible erasure) and the formal metric A = δ×σ.

*This paper defines the rules. All other papers are produced by these rules.*

### 2. Lexical Field Coherence: A Lightweight Document Diagnostic
**`papers/02-lexical-coherence/`** — arXiv: cs.CL

Proxy 4 — a keyword-based coherence metric that operates without embeddings or GPU. Decomposes coherence into cos(θ) and divergence into sin(θ) across manually defined lexical fields. Used to diagnose document gaps during LOGOS cycles.

*This paper is the cheap diagnostic. It finds what's broken without heavy tooling.*

### 3. The Quintilian Grid: Triangulated Coherence Across Seven Dimensions
**`papers/03-quintilian-grid/`** — arXiv: cs.CL

Extends Proxy 4 to 7 dimensions (QUOI, COMMENT, POURQUOI, COMBIEN, QUAND, QUI, OÙ). Validated on 200 PubMed articles: C_tri discriminates retracted from valid articles (p = 0.008). The communicative fertility score I = ½sin(2θ) is a geometric consequence, not a predictor.

*This paper is the empirical validation. The PubMed test proves the metric measures real structure.*

### 4. MIRA: Biological Framework for Distributed Cognition
**`papers/04-mira-biological/`** — arXiv: q-bio.NC

The biological substrate. Proposes that mycelial networks maintain distributed cognition through topological persistence. Defines the MIRA-0 experimental protocol (72h bioelectric recording, hardware < 100€).

*This paper extends the framework from text to biology. Speculative but testable.*

### 5. QDCB: Quantum Decoherence as Dimensional Coherence Bridge
**`papers/05-qdcb/`** — arXiv: quant-ph

The physics conjecture. Proposes that quantum decoherence is dimensional projection, carried by φ_DM through black hole singularities. Six falsifiable predictions. Explicitly speculative.

*This paper is the most ambitious and the most vulnerable. Read it last.*

### 6. The Semantic Clausius Bound: From Entropy to Erasure
**`papers/06-landauer-bridge/`** — Working paper

The theorem. Proves that S ≥ −ln(C) holds if and only if geom_mean(δ) ≥ e⁻¹. Tests the Landauer bridge through SABBAT (irreversible erasure). Result: S ∝ I (r = 0.94, p = 0.019).

*This paper closes the theoretical gap. The bound is a theorem, not an analogy.*

## The Tools

| Tool | What it measures | GPU? | Scale |
|------|-----------------|------|-------|
| `omega_formal.py` | A = δ×σ (relative novelty) | Yes | Token |
| `proxy4_tool.py` | C_tri (lexical coherence) | No | Paragraph |
| `proxy4_watch.py` | Live drift detection | No | Conversation |

They are **orthogonal** (r = −0.15): A measures content novelty, C_tri measures structural coherence. Together they detect what neither detects alone.

## Key Results

| Test | Result | N | p |
|------|--------|---|---|
| ω = δ/σ refuted | Classifies AI above research | 10 | — |
| A = δ×σ cross-substrate | r = 0.954 | 10 | < 0.0001 |
| Clausius S ≥ −ln(C) | Theorem proved | 35 | — |
| C_tri fraud detection | Retracted vs valid | 200 | 0.008 |
| δ innovation | Realized vs latent | 26 | 0.012 |
| SABBAT S ∝ I | Dissipation ∝ information | 5 | 0.019 |
| SABBAT A change | +31.7% after erasure | 1 cycle | — |

## Reproducibility

All experiments run in Google Colab (free tier, T4 GPU). Notebooks in `notebooks/` reproduce every result from scratch.

## Citation

```bibtex
@misc{baillif2026logos,
  author = {Baillif, Novan},
  title = {LOGOS: Cyclic Corrective Architecture for Human-LLM Distributed Cognition},
  year = {2026},
  publisher = {arXiv},
  note = {cs.AI}
}
```

## License

All Rights Reserved — Novan Baillif, MIRA Research, La Réunion, 2026.
