#!/usr/bin/env python3
"""
omega_formal.py v2 — Mesure formelle de A = δ×σ (Relative Novelty)

Corrections v6:
  ω = δ/σ RÉFUTÉ → A = δ×σ
  L2 norm → cosine displacement  
  σ filtré (tokens < 1 bit exclus)
  Théorème prouvé: S ≥ −ln(C) ⟸ geom_mean(δ) ≥ e⁻¹ (condition suffisante)

Usage:
  python omega_formal.py                        # demo proxy4 (no GPU)
  python omega_formal.py measure f1.txt f2.txt  # formel (GPU)
  python omega_formal.py batch cycles/          # batch (GPU)
  python omega_formal.py proxy4 f1.txt f2.txt   # proxy4 entre 2 textes

Requires: pip install torch transformers numpy scipy
Novan Baillif — MIRA Research — Avril 2026
"""

import sys, json, math
from pathlib import Path
import numpy as np

# ═══════════════════════════════════════════════════════════════
# 1. MODÈLE
# ═══════════════════════════════════════════════════════════════

def load_model(name="mistralai/Mistral-7B-v0.1"):
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM
    print(f"Loading {name}...")
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    kwargs = {"output_hidden_states": True, "trust_remote_code": True}
    if dev == "cuda":
        try:
            from transformers import BitsAndBytesConfig
            kwargs["quantization_config"] = BitsAndBytesConfig(
                load_in_4bit=True, bnb_4bit_compute_dtype=torch.float16,
                bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True)
            kwargs["device_map"] = "auto"
            kwargs["torch_dtype"] = torch.float16
        except Exception:
            kwargs["device_map"] = "auto"
            kwargs["torch_dtype"] = torch.float16
    m = AutoModelForCausalLM.from_pretrained(name, **kwargs)
    if dev == "cpu": m = m.to(dev)
    t = AutoTokenizer.from_pretrained(name, trust_remote_code=True)
    m.eval()
    print(f"Loaded on {dev}")
    return m, t, dev

# ═══════════════════════════════════════════════════════════════
# 2. MESURE A = δ×σ
# ═══════════════════════════════════════════════════════════════

def measure_omega(text, model, tokenizer, device,
                  label="unnamed", max_tokens=2048, sigma_min=1.0):
    """
    Mesure formelle:
      δ = cosine displacement (direction, pas magnitude)
      σ = Shannon entropy (bits), filtré σ ≥ sigma_min
      A = mean(δ) × mean(σ) = relative novelty
      S ≥ −ln(C) vérifié (théorème si geom_mean(δ) ≥ 1/e)
    """
    import torch, torch.nn.functional as F

    inp = tokenizer(text, return_tensors="pt", truncation=True,
                    max_length=max_tokens).to(device)
    n = inp["input_ids"].shape[1]
    if n < 5:
        print(f"  {label}: trop court ({n} tokens)")
        return None

    with torch.no_grad():
        out = model(**inp)

    # σ — float32 pour éviter NaN
    logits = out.logits[0].float()
    probs = torch.softmax(logits[:-1], dim=-1)
    sigma = -(probs * torch.log2(probs + 1e-9)).sum(dim=-1).cpu().numpy()

    # δ — cosine displacement
    h = out.hidden_states[-1][0].float()
    delta = (1 - F.cosine_similarity(h[:-1], h[1:], dim=-1)).cpu().numpy()

    # Filtrage
    mask = sigma > sigma_min
    nv = int(np.sum(mask))
    pct = round(100 * (1 - nv / max(len(delta), 1)), 1)

    # Moyennes
    md = float(np.mean(delta))
    ms = float(np.mean(sigma))
    A = md * ms

    # Clausius
    sv = sigma[mask]
    dv = delta[mask]
    ov = dv / sv
    S = float(np.sum(sv))
    lnC = float(np.sum(np.log(np.maximum(ov, 1e-10))))
    nlnC = -lnC
    cl = S >= nlnC

    # Théorème: geom_mean(δ) ≥ e⁻¹
    if nv > 0:
        gmd = float(np.exp(np.mean(np.log(np.maximum(dv, 1e-10)))))
    else:
        gmd = 0.0
    th = gmd >= np.exp(-1)

    print(f"  {label}:")
    print(f"    {n} tok ({nv} valides, {pct}% filtres)")
    print(f"    mean ω = {float(np.nanmean(ov)):.4f}  median ω = {float(np.nanmedian(ov)):.4f}")
    print(f"    δ_cos = {md:.4f}  σ = {ms:.2f} bits")
    print(f"    S = {S:.1f}  -ln(C) = {nlnC:.1f}  Clausius: {'✓' if cl else '✗'}")

    return {
        "label": label, "n_tokens": n, "n_valid": nv, "pct_filtered": pct,
        "mean_delta": md, "mean_sigma": ms, "A": A,
        "mean_omega": float(np.nanmean(ov)), "median_omega": float(np.nanmedian(ov)),
        "total_S": S, "neg_ln_C": nlnC, "clausius_holds": cl,
        "clausius_margin": S - nlnC,
        "geom_mean_delta": gmd, "theorem_holds": th,
    }

# ═══════════════════════════════════════════════════════════════
# 3. PROXY 4 (sans modèle)
# ═══════════════════════════════════════════════════════════════

FIELDS = {
    "thermodynamique": ["entrop", "dissip", "equilibre", "thermodynami", "clausius"],
    "cognition": ["cogniti", "distribu", "hutchins", "couple", "coupling"],
    "correction": ["correct", "corrig", "fix", "self-correct", "rectif"],
    "protocole": ["protocol", "station", "cycle", "pipeline", "function"],
    "mesure": ["mesur", "metric", "proxy", "score", "quantit", "ratio"],
    "triangulation": ["triangul", "aveugle", "blind", "convergence"],
    "destruction": ["detruire", "destroy", "kill", "mort", "dead", "elimin"],
    "production": ["produi", "produce", "output", "generat", "creat"],
    "honnetete": ["honnete", "honesty", "sincer", "confabul", "hallucin"],
    "transfert": ["transfer", "substrat", "substrate", "portable"],
    "accumulation": ["accumul", "cathedral", "inflation", "guardrail"],
    "structure": ["structur", "architect", "system", "framework", "cycli"],
}

def proxy4(t1, t2, fields=None):
    """Cohérence lexicale entre deux textes. Pas de modèle requis."""
    if fields is None: fields = FIELDS
    def cf(t):
        tl = t.lower(); w = max(len(t.split()), 1)
        return {f: sum(tl.count(k) for k in ks) / w * 1000 for f, ks in fields.items()}
    c1, c2 = cf(t1), cf(t2)
    loc = []
    for f in fields:
        v1, v2 = c1.get(f, 0), c2.get(f, 0)
        if v1 == 0 and v2 == 0: continue
        mu = (v1 + v2) / 2
        if mu == 0: continue
        r = min(abs(v1 - v2) / 2 / mu, 1.0)
        loc.append({"cos": math.sqrt(max(0, 1 - r**2)), "mu": mu})
    if not loc: return {"C": 0.0, "theta": 90.0, "zone": "DISCONNECTED"}
    tm = sum(x["mu"] for x in loc)
    C = sum((x["mu"] / tm) * x["cos"] for x in loc)
    theta = math.degrees(math.acos(min(C, 1.0)))
    if theta < 20: z = "REDUNDANT"
    elif theta < 35: z = "accord"
    elif theta < 55: z = "FERTILE"
    elif theta < 70: z = "tension"
    else: z = "DISCONNECTED"
    return {"C": round(C, 4), "theta": round(theta, 1), "zone": z}

# ═══════════════════════════════════════════════════════════════
# 4. SABBAT (effacement irréversible + Landauer)
# ═══════════════════════════════════════════════════════════════

def test_sabbat(before, after, killed, model, tokenizer, device):
    """
    Test SABBAT: mesure l'information irréversiblement perdue.
    
    before: texte avant SABBAT
    after: texte après (KILLED supprimés)
    killed: liste de propositions détruites
    
    I > 0 → redondant (info dans le Seed)
    I < 0 → unique (vraiment effacé)
    Coût Landauer: bits × kT·ln2
    """
    print(f"\n{'='*60}")
    print(f"  TEST SABBAT: {len(killed)} propositions KILLED")
    print(f"{'='*60}")

    rb = measure_omega(before, model, tokenizer, device, "AVANT_SABBAT")
    ra = measure_omega(after, model, tokenizer, device, "APRES_SABBAT")

    Ab = rb["A"] if rb else 0
    Aa = ra["A"] if ra else 0

    total_bits = 0
    results = []
    print(f"\n  {'#':>3} {'σ_seul':>8} {'σ_cond':>8} {'I':>8} {'Bits':>6} {'Statut'}")
    print(f"  {'-'*50}")

    for i, prop in enumerate(killed):
        rs = measure_omega(prop, model, tokenizer, device, f"K{i}_seul", 128)
        rc = measure_omega(after + " " + prop, model, tokenizer, device, f"K{i}_cond", 512)
        if rs and rc:
            I = rs["mean_sigma"] - rc["mean_sigma"]
            bits = rs["total_S"]
            total_bits += bits
            st = "REDONDANT" if I > 0.3 else ("UNIQUE" if I < -0.3 else "PARTIEL")
            results.append({"I": I, "bits": bits, "status": st})
            print(f"  {i+1:>3} {rs['mean_sigma']:>8.3f} {rc['mean_sigma']:>8.3f} "
                  f"{I:>+8.3f} {bits:>6.1f} {st}")

    cost = total_bits * 2.87e-21
    n_uniq = sum(1 for r in results if r["status"] == "UNIQUE")
    n_red = sum(1 for r in results if r["status"] == "REDONDANT")

    print(f"\n  A(avant)  = {Ab:.3f}")
    print(f"  A(après)  = {Aa:.3f}  (ΔA = {Aa-Ab:+.3f}, {(Aa-Ab)/max(Ab,0.001)*100:+.1f}%)")
    print(f"  Bits effacés: {total_bits:.0f}")
    print(f"  Coût Landauer: {cost:.2e} J")
    print(f"  Uniques: {n_uniq}/{len(results)}")
    print(f"  Redondants: {n_red}/{len(results)}")

    return {"A_before": Ab, "A_after": Aa, "delta_A": Aa - Ab,
            "bits": total_bits, "cost": cost, "results": results}

# ═══════════════════════════════════════════════════════════════
# 5. THÉORÈME
# ═══════════════════════════════════════════════════════════════

def verify_theorem(results):
    """
    Théorème (Borne de Clausius Sémantique):
    
    S ≥ −ln(C) ⟸ geom_mean(δᵢ) ≥ e⁻¹ ≈ 0.368
    
    Preuve:
      S ≥ −ln(C) ⟺ Σ(σᵢ − ln σᵢ) + Σln(δᵢ) ≥ 0
      Lemme: x − ln(x) ≥ 1 (min à x=1)
      Comme σᵢ ≥ 1: Σ(σᵢ − ln σᵢ) ≥ N
      Tient si N + Σln(δᵢ) ≥ 0 ⟺ (Πδᵢ)^(1/N) ≥ e⁻¹. ∎
    """
    threshold = np.exp(-1)
    valid = [r for r in results if r is not None]
    
    print(f"\n{'='*60}")
    print(f"  THÉORÈME: S ≥ −ln(C) ⟸ geom_mean(δ) ≥ e⁻¹ = {threshold:.4f}")
    print(f"{'='*60}")
    print(f"  {'Label':<25} {'geom_δ':>8} {'≥1/e':>5} {'Clausius':>8} {'Marge':>8}")
    print(f"  {'-'*55}")
    
    n_pass = 0
    for r in valid:
        gd = r.get("geom_mean_delta", 0)
        th = "✓" if r.get("theorem_holds") else "✗"
        cl = "✓" if r.get("clausius_holds") else "✗"
        m = r.get("clausius_margin", 0)
        if r.get("theorem_holds"): n_pass += 1
        print(f"  {r['label']:<25} {gd:>8.4f} {th:>5} {cl:>8} {m:>8.1f}")
    
    print(f"\n  {n_pass}/{len(valid)} satisfont la condition du théorème")

# ═══════════════════════════════════════════════════════════════
# 6. CLI
# ═══════════════════════════════════════════════════════════════

def run_demo():
    print("\n  DEMO — Proxy 4 (sans modèle)\n")
    t1 = "LOGOS identifies drifts accumulation compliance ritual. A measures novelty."
    t2 = "The protocol corrects by destruction not accumulation. Sabbat erases."
    r = proxy4(t1, t2)
    print(f"  C = {r['C']}  θ = {r['theta']}°  [{r['zone']}]")
    print(f"\n  Pour mesure formelle: python omega_formal.py measure input.txt output.txt")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)

    cmd = sys.argv[1]
    if cmd == "demo":
        run_demo()
    elif cmd == "measure" and len(sys.argv) >= 4:
        mn = sys.argv[4] if len(sys.argv) > 4 else "mistralai/Mistral-7B-v0.1"
        with open(sys.argv[2]) as f: t1 = f.read()
        with open(sys.argv[3]) as f: t2 = f.read()
        m, t, d = load_model(mn)
        r1 = measure_omega(t1, m, t, d, Path(sys.argv[2]).stem)
        r2 = measure_omega(t2, m, t, d, Path(sys.argv[3]).stem)
        if r1 and r2:
            print(f"\n  ΔA = {r2['A']-r1['A']:+.3f}")
            verify_theorem([r1, r2])
    elif cmd == "batch" and len(sys.argv) >= 3:
        mn = sys.argv[3] if len(sys.argv) > 3 else "mistralai/Mistral-7B-v0.1"
        d = Path(sys.argv[2])
        pairs = []
        for f in sorted(d.glob("*_input.txt")):
            o = f.parent / f.name.replace("_input.txt", "_output.txt")
            if o.exists(): pairs.append((f.stem.replace("_input",""), f, o))
        if not pairs:
            print(f"No *_input.txt/*_output.txt pairs in {d}")
            sys.exit(1)
        m, t, dev = load_model(mn)
        all_r = []
        for name, fi, fo in pairs:
            print(f"\n{'='*60}\n  CYCLE: {name}\n{'='*60}")
            with open(fi) as f: ti = f.read()
            with open(fo) as f: to = f.read()
            ri = measure_omega(ti, m, t, dev, f"{name}_input")
            ro = measure_omega(to, m, t, dev, f"{name}_output")
            if ri and ro:
                print(f"\n  ΔA = {ro['A']-ri['A']:+.3f}")
            all_r.extend([ri, ro])
        verify_theorem(all_r)
    elif cmd == "proxy4" and len(sys.argv) >= 4:
        with open(sys.argv[2]) as f: t1 = f.read()
        with open(sys.argv[3]) as f: t2 = f.read()
        print(json.dumps(proxy4(t1, t2), indent=2))
    else:
        print(__doc__)
