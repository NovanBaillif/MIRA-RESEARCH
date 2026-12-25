#!/usr/bin/env python3
"""
proxy4_tool.py — Diagnostic de cohérence documentaire (7 dimensions Quintilien)

Mesure C_tri entre sections consécutives d'un document.
Identifie les gaps (C < 0.5), les ruptures (C < 0.3), et les zones fertiles.
Pas besoin de GPU — fonctionne par comptage de champs lexicaux.

Usage:
  python proxy4_tool.py document.md              # diagnostic complet
  python proxy4_tool.py doc1.md doc2.md           # cohérence entre deux docs
  python proxy4_tool.py --dir papers/             # batch sur un dossier

Testé sur N=200 résumés PubMed (p = 0.008), mais groupes non appariés (type, année) :
ne démontre pas une détection de fraude. Voir papier 03, avis de correction.
Novan Baillif — MIRA Research — Avril 2026
"""

import sys, json, math, re, glob
from pathlib import Path

# ═══════════════════════════════════════════════════════════════
# DIMENSIONS QUINTILIENNES (QUOI, COMMENT, POURQUOI, COMBIEN, QUAND, QUI, OÙ)
# ═══════════════════════════════════════════════════════════════

DIMS = {
    "C_lex": {
        "method": ["method", "approach", "technique", "procedure", "protocol"],
        "result": ["result", "finding", "outcome", "show", "demonstrate", "reveal"],
        "hypothesis": ["hypothes", "predict", "expect", "propos", "aim", "objective"],
        "statistics": ["significant", "p-value", "confidence", "correlation", "regress"],
        "population": ["patient", "subject", "participant", "cohort", "sample", "group"],
        "intervention": ["treatment", "therapy", "drug", "dose", "intervention", "placebo"],
    },
    "C_str": {
        "definition": ["define", "definition", "is defined as", "means", "refers to"],
        "enumeration": ["first", "second", "third", "finally", "additionally"],
        "example": ["example", "instance", "such as", "e.g.", "for instance"],
        "transition": ["however", "moreover", "furthermore", "nevertheless", "therefore"],
        "caveat": ["caveat", "limitation", "although", "despite", "but", "however"],
        "methodology": ["method", "protocol", "procedure", "approach", "technique"],
    },
    "C_arg": {
        "causal": ["because", "cause", "therefore", "thus", "hence", "consequently"],
        "reason": ["reason", "why", "since", "given that", "due to"],
        "conditional": ["if", "unless", "provided", "assuming", "when"],
        "opposition": ["but", "however", "although", "despite", "yet", "nevertheless"],
        "evidence": ["evidence", "data", "shows", "demonstrates", "confirms", "suggest"],
        "concession": ["admittedly", "granted", "acknowledge", "accept", "limitation"],
        "falsification": ["refute", "fail", "disprove", "contradict", "reject", "negative"],
    },
    "C_quant": {
        "magnitude": ["10", "100", "1000", "million", "fold"],
        "units": ["%", "mg", "kg", "ml", "mmol", "CI", "OR", "HR", "RR"],
        "precision": ["approximately", "roughly", "exactly", "mean", "median", "SD"],
        "comparison": ["greater", "less", "higher", "lower", "more", "fewer", "versus"],
    },
    "C_temp": {
        "sequence": ["then", "next", "after", "before", "first", "finally", "step"],
        "duration": ["hour", "minute", "day", "week", "month", "year", "during"],
        "planning": ["follow-up", "baseline", "endpoint", "prospective", "retrospective"],
    },
    "C_ref": {
        "citation": ["et al", "study", "trial", "review", "meta-analysis"],
        "self_reference": ["we", "our", "this study", "the present", "our study"],
        "agent": ["patient", "clinician", "investigator", "author", "reviewer"],
    },
    "C_ctx": {
        "spatial": ["hospital", "center", "clinic", "country", "region", "site"],
        "scale": ["scale", "level", "global", "local", "national", "multi"],
        "domain": ["domain", "field", "area", "discipline", "specialty"],
    },
}

# ═══════════════════════════════════════════════════════════════
# CORE
# ═══════════════════════════════════════════════════════════════

def count_norm(text, fields):
    tl = text.lower()
    w = max(len(text.split()), 1)
    return {f: sum(tl.count(k) for k in ks) / w * 1000 for f, ks in fields.items()}


def dim_coh(t1, t2, fields):
    c1, c2 = count_norm(t1, fields), count_norm(t2, fields)
    loc = []
    for f in fields:
        v1, v2 = c1.get(f, 0), c2.get(f, 0)
        if v1 == 0 and v2 == 0:
            continue
        mu = (v1 + v2) / 2
        if mu == 0:
            continue
        r = min(abs(v1 - v2) / 2 / mu, 1.0)
        loc.append({"cos": math.sqrt(max(0, 1 - r**2)), "mu": mu})
    if not loc:
        return 0.0
    tm = sum(x["mu"] for x in loc)
    return sum((x["mu"] / tm) * x["cos"] for x in loc)


def tri_coh(t1, t2):
    scores = {d: dim_coh(t1, t2, f) for d, f in DIMS.items()}
    active = [v for v in scores.values() if v > 0]
    if not active:
        return 0.0, scores
    return math.sqrt(sum(v**2 for v in active) / len(active)), scores


def split_sections(text):
    sections = []
    current_title = "PREAMBLE"
    current_lines = []
    for line in text.split("\n"):
        if line.startswith("## ") or line.startswith("# "):
            if current_lines:
                body = "\n".join(current_lines).strip()
                if len(body.split()) > 20:
                    sections.append((current_title, body))
            current_title = line.strip("#* ").strip()
            current_lines = []
        else:
            current_lines.append(line)
    if current_lines:
        body = "\n".join(current_lines).strip()
        if len(body.split()) > 20:
            sections.append((current_title, body))
    return sections


# ═══════════════════════════════════════════════════════════════
# DIAGNOSTIC
# ═══════════════════════════════════════════════════════════════

def diagnose(filepath):
    with open(filepath) as f:
        text = f.read()

    sections = split_sections(text)
    name = Path(filepath).stem

    print(f"\n{'='*65}")
    print(f"  PROXY 4 DIAGNOSTIC: {name}")
    print(f"  {len(sections)} sections")
    print(f"{'='*65}")

    if len(sections) < 2:
        print("  Not enough sections for transition analysis.")
        return

    transitions = []
    gaps = 0

    print(f"\n  {'C':>5} {'Status':>6}  Transition")
    print(f"  {'-'*55}")

    for i in range(len(sections) - 1):
        C, scores = tri_coh(sections[i][1], sections[i+1][1])
        transitions.append(C)

        if C < 0.3:
            status = "✗ RUP"
            gaps += 1
        elif C < 0.5:
            status = "! GAP"
            gaps += 1
        elif C < 0.7:
            status = "~ OK "
        else:
            status = "✓ BON"

        t1 = sections[i][0][:22]
        t2 = sections[i+1][0][:22]
        print(f"  {C:.3f} {status}  §{i} {t1:<22} → {t2}")

    avg = sum(transitions) / len(transitions)
    mn = min(transitions)

    print(f"\n  RÉSUMÉ:")
    print(f"    C moyen:     {avg:.3f}")
    print(f"    C minimum:   {mn:.3f}")
    print(f"    Gaps (<0.5): {gaps}/{len(transitions)}")

    if gaps == 0:
        print(f"    VERDICT: ✓ Document cohérent")
    elif gaps <= 2:
        print(f"    VERDICT: ~ {gaps} gap(s) à threader")
    else:
        print(f"    VERDICT: ✗ {gaps} gaps — threading nécessaire")

    return {"file": name, "sections": len(sections),
            "C_mean": round(avg, 3), "C_min": round(mn, 3),
            "gaps": gaps, "transitions": len(transitions)}


def compare(file1, file2):
    with open(file1) as f:
        t1 = f.read()
    with open(file2) as f:
        t2 = f.read()

    C, scores = tri_coh(t1, t2)
    theta = math.degrees(math.acos(min(C, 1.0)))
    I = min(C, 1.0) * math.sqrt(max(0, 1 - min(C, 1.0)**2))

    print(f"\n  COHÉRENCE: {Path(file1).stem} ↔ {Path(file2).stem}")
    print(f"  C_tri = {C:.4f}  θ = {theta:.1f}°  I = {I:.4f}")
    print(f"\n  Par dimension:")
    for d, v in scores.items():
        bar = "█" * int(v * 20)
        print(f"    {d:<8} {v:.3f} {bar}")


# ═══════════════════════════════════════════════════════════════
# CLI
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)

    if sys.argv[1] == "--dir" and len(sys.argv) >= 3:
        files = sorted(glob.glob(f"{sys.argv[2]}/*.md"))
        results = []
        for f in files:
            r = diagnose(f)
            if r:
                results.append(r)
        if results:
            print(f"\n{'='*65}")
            print(f"  BATCH SUMMARY")
            print(f"{'='*65}")
            for r in sorted(results, key=lambda x: x["gaps"], reverse=True):
                status = "✓" if r["gaps"] == 0 else f"✗ {r['gaps']} gaps"
                print(f"  {r['file']:<35} C={r['C_mean']:.3f}  {status}")
    elif len(sys.argv) == 2:
        diagnose(sys.argv[1])
    elif len(sys.argv) == 3:
        compare(sys.argv[1], sys.argv[2])
