# Experimental Results

Raw data from all tests executed during the April 2026 session.

| File | Test | N |
|------|------|---|
| N133_summary.json | A = δ×σ across 133 segments | 133 |
| pubmed_200.json | Falsification: retracted vs valid | 200 |
| innovation_26.json | δ, realized vs latent (raw test; explained by token length, see paper 03 notice) | 26 |
| innovation_26_items.csv | Per-pair δ, σ and token counts, both prompt wordings | 26 |
| sabbat_35.json | SABBAT: information mutuelle (I × A is an artifact, see paper 06 §7.3) | 35 |
| sabbat_35_items.csv | SABBAT: per-proposition measurements | 35 |
| boundary_7.json | Theorem boundary test | 7 |
| cycles_3.json | PANTHÉON cycle A measurement | 3 |

All tests reproductible via notebooks/ or omega_formal.py.
