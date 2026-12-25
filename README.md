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
│   └── 06-semantic-clausius/        # The bound
│       ├── Semantic_Clausius_Bound.pdf
│       └── Semantic_Clausius_Bound.md
│
├── tools/                           # Measurement instruments
│   ├── omega_formal.py              # A = δ×σ + theorem + SABBAT
│   ├── proxy4_tool.py               # 7-dim coherence diagnostic
│   └── proxy4_watch.py              # Live conversation monitor
│
├── notebooks/
│   └── README.md                    # Setup cell and list of experiments
│
├── data/
│   └── results/                     # Summaries of experimental outputs
│       ├── N133_summary.json
│       ├── boundary_7.json
│       ├── cycles_3.json
│       ├── innovation_26.json
│       ├── innovation_26_items.csv
│       ├── pubmed_200.json
│       ├── sabbat_35.json
│       └── sabbat_35_items.csv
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

*This paper is the cheap diagnostic, and its tests are mostly negative. On public data, grouping words into fields brings no practical gain over the words themselves; the metric finds artificial breaks less well than word overlap (59 to 90% against 97%); and its score also rises when meaningless words are inserted (paper 02, §3.5 to §3.7 and §4.5).*

### 3. The Quintilian Grid: Triangulated Coherence Across Seven Dimensions
**`papers/03-quintilian-grid/`** — arXiv: cs.CL

Extends Proxy 4 to 7 dimensions (QUOI, COMMENT, POURQUOI, COMBIEN, QUAND, QUI, OÙ). Tested on 200 PubMed abstracts: C_tri differs between retracted publications and 2023 clinical trials (p = 0.008), but the groups were not matched by article type or year, so this does **not** show fraud detection (paper 03, correction notice). The communicative fertility score I = ½sin(2θ) is a geometric consequence, not a predictor.

*This paper describes the full tool. It is not validated: the PubMed test does not establish what the metric measures.*

### 4. MIRA: Biological Framework for Distributed Cognition
**`papers/04-mira-biological/`** — arXiv: q-bio.NC

The biological substrate. Proposes that mycelial networks maintain distributed cognition through topological persistence. Defines the MIRA-0 experimental protocol (72h bioelectric recording). A proposal that reports no data; several definitions were corrected in December 2026.

*This paper extends the framework from text to biology. Speculative but testable.*

### 5. QDCB: Quantum Decoherence as Dimensional Coherence Bridge
**`papers/05-qdcb/`** — arXiv: quant-ph

The physics conjecture. Proposes that quantum decoherence is dimensional projection, carried by φ_DM through black hole singularities. Six predictions, none confirmed; the one tested so far (black hole mergers near cosmic voids) is inconclusive. Explicitly speculative.

*This paper is the most ambitious and the most vulnerable. Read it last.*

### 6. The Semantic Clausius Bound: From Entropy to Erasure
**`papers/06-semantic-clausius/`** — Working paper

The bound. Proves that geom_mean(δ) ≥ e⁻¹ is **sufficient** for S ≥ −ln(C) (tokens with σ ≥ 1 bit). It is not necessary: in the boundary test, a repetitive text violates the condition and the bound still holds (`data/results/boundary_7.json`). SABBAT: the correlation between I and A was r = 0.94 on 5 propositions and r = 0.68 on 35, but it is **an artifact of construction**: both quantities contain the same term, and shuffled data give r ≈ 0.72 (paper 06, §7.3). S ∝ I is not supported (r = 0.15, p = 0.39). I does not significantly separate killed from surviving propositions (p = 0.073). The physical bridge to Landauer is **not established**.

*The bound is a mathematical inequality. It is not evidence of a thermodynamic law of meaning.*

## The Tools

| Tool | What it measures | GPU? | Scale |
|------|-----------------|------|-------|
| `omega_formal.py` | A = δ×σ (relative novelty) | Yes | Token |
| `proxy4_tool.py` | C_tri (lexical coherence) | No | Paragraph |
| `proxy4_watch.py` | Live drift detection | No | Conversation |

On 10 texts, A and C_tri are not significantly correlated (r = −0.15, p = 0.67). This does not show that they are independent, and no test reported here shows that using them together detects more than either alone.

## Key Results

| Test | Result | N | p |
|------|--------|---|---|
| ω = δ/σ refuted | Classifies AI above research | 10 | — |
| A = δ×σ cross-substrate | r = 0.954 | 10 | < 0.0001 |
| Clausius S ≥ −ln(C) | Sufficient condition proved; no violation observed | 140 | — |
| C_tri, retracted publications vs 2023 clinical trials | Groups differ, but not matched by type or year: fraud detection not shown | 200 | 0.008 |
| δ innovation, realized vs latent | Explained by word length (raw p = 0.012); no effect once accounted for | 26 | 0.51 |
| SABBAT, I × A | r = 0.68, artifact of construction (shuffled data: r ≈ 0.72) | 35 | — |
| SABBAT, S ∝ I | Not supported, r = 0.15 | 35 | 0.39 |
| SABBAT, killed vs surviving propositions | Not significant | 35 | 0.073 |
| PANTHÉON cycle, net change in A | −0.05 over 3 papers: no improvement shown | 3 | — |
| SABBAT A change | +31.7% after erasure | 1 cycle | — |

## Reproducibility

All experiments run in Google Colab (free tier, T4 GPU). `notebooks/README.md` gives the setup cell; the experiment notebooks themselves are not published yet, so the results cannot be fully reproduced from this repository alone.

## Status and follow-up

Last research commit: April 2026. The metric ω, then A = δ×σ, led to `A_cov`, calibrated in [omega-cov](https://github.com/NovanBaillif/omega-cov): it separates human-written Wikipedia prose from Mistral-7B generations (AUC 0.918, n = 491 pairs) and does **not** separate true from false answers (AUC 0.515, n = 383). Start there for the measurement work.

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
