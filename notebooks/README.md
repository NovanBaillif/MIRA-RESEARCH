# Notebooks

All experiments run in Google Colab (free tier, T4 GPU).

## How to use

1. Open [Google Colab](https://colab.research.google.com)
2. Create a new notebook
3. Copy the setup cell below, then copy any experiment cell

## Setup (run first)

```python
!pip install transformers accelerate bitsandbytes scipy -q

import torch, math, numpy as np
from scipy import stats
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
import torch.nn.functional as F

model_name = "mistralai/Mistral-7B-v0.1"
model = AutoModelForCausalLM.from_pretrained(
    model_name, quantization_config=BitsAndBytesConfig(
        load_in_4bit=True, bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True),
    device_map="auto", output_hidden_states=True, torch_dtype=torch.float16)
tokenizer = AutoTokenizer.from_pretrained(model_name)
device = "cuda"
model.eval()

def measure_omega(text, label="unnamed", max_tokens=2048, sigma_min=1.0):
    inp = tokenizer(text, return_tensors="pt", truncation=True, max_length=max_tokens).to(device)
    n = inp["input_ids"].shape[1]
    if n < 5: return None
    with torch.no_grad(): out = model(**inp)
    logits = out.logits[0].float()
    probs = torch.softmax(logits[:-1], dim=-1)
    sigma = -(probs * torch.log2(probs + 1e-9)).sum(dim=-1).cpu().numpy()
    h = out.hidden_states[-1][0].float()
    delta = (1 - F.cosine_similarity(h[:-1], h[1:], dim=-1)).cpu().numpy()
    mask = sigma > sigma_min
    nv = int(np.sum(mask))
    sv, dv = sigma[mask], delta[mask]
    ov = dv / sv
    S = float(np.sum(sv))
    lnC = float(np.sum(np.log(np.maximum(ov, 1e-10))))
    nlnC = -lnC
    md, ms = float(np.mean(delta)), float(np.mean(sigma))
    print(f"  {label}: {n} tok ({nv} valid), δ={md:.4f}, σ={ms:.2f}, A={md*ms:.3f}, "
          f"S={S:.1f}, -lnC={nlnC:.1f}, Clausius: {'✓' if S>=nlnC else '✗'}")
    return {"label": label, "n_tokens": n, "n_valid": nv,
            "mean_delta": md, "mean_sigma": ms, "A": md * ms,
            "total_S": S, "neg_ln_C": nlnC, "clausius_holds": S >= nlnC,
            "pct_filtered": round(100*(1-nv/max(len(delta),1)),1)}

print("Ready")
```

## Experiments

Each experiment below is a standalone cell. Copy into Colab after setup.

### 01 — Validate A = δ×σ (N=133)
Downloads 75 PubMed abstracts + 29 Wikipedia articles. Tests discrimination.
→ See `01_validate_A_delta_sigma` cell in the session transcript.

### 02 — Falsification PubMed (N=200)
100 retracted publications vs 100 clinical trials from 2023 (not matched by type or year). Tests whether C_tri differs; does not show fraud detection (paper 03).
→ See `02_falsification_pubmed` cell in the session transcript.

### 03 — Innovation δ (N=26)
26 concept pairs. Tests realized vs latent innovation: the difference is explained by token length (paper 03).
→ See `03_innovation_delta` cell in the session transcript.

### 04 — SABBAT test (N=35)
35 propositions KILLED/SURVIVED. Tests S ∝ I: not supported (paper 06, §7.3).
→ See `04_sabbat_test` cell in the session transcript.

### 05 — PANTHÉON cycles (N=3)
v5 → v6 cycle measurement on 3 papers.
→ See `05_pantheon_cycles` cell in the session transcript.

### 06 — Boundary test (N=7)
Repetitive texts to test theorem violation.
→ See `06_boundary_test` cell in the session transcript.

## Full session transcript

All cells are preserved in the conversation history. Each experiment
was designed, executed, and analyzed in a single session (April 12, 2026).
