#!/usr/bin/env python3
"""
proxy4_watch.py — Moniteur de dérive conversationnelle

Surveille un fichier de conversation en temps réel.
Détecte accumulation, dissipation, et ruptures de cohérence.
Déclenche les alertes LOGOS (3 accumulations → Station Silence).

Usage:
  python proxy4_watch.py conversation.md           # analyse statique
  python proxy4_watch.py conversation.md --watch    # surveillance continue
  python proxy4_watch.py conversation.md --kenos    # diagnostic Kénose

Pas besoin de GPU.
Novan Baillif — MIRA Research — Avril 2026
"""

import sys, time, math, os
from pathlib import Path

# ═══════════════════════════════════════════════════════════════
# CHAMPS LEXICAUX (version LOGOS — orientée correction)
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

# ═══════════════════════════════════════════════════════════════
# CORE
# ═══════════════════════════════════════════════════════════════

def count_fields(text):
    tl = text.lower()
    w = max(len(text.split()), 1)
    return {f: sum(tl.count(k) for k in ks) / w * 1000 for f, ks in FIELDS.items()}


def coherence(t1, t2):
    c1, c2 = count_fields(t1), count_fields(t2)
    loc = []
    for f in FIELDS:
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


def split_exchanges(text):
    """Split conversation into exchanges (by empty lines or markers)."""
    exchanges = []
    current = []
    for line in text.split("\n"):
        if line.strip() == "" and current:
            block = "\n".join(current).strip()
            if len(block.split()) > 15:
                exchanges.append(block)
            current = []
        else:
            current.append(line)
    if current:
        block = "\n".join(current).strip()
        if len(block.split()) > 15:
            exchanges.append(block)
    return exchanges


def density_ratio(t1, t2):
    """P1: density ratio (propositions out / propositions in)."""
    def count_props(t):
        return len([s for s in t.split('.') if len(s.split()) >= 4])
    p_in = max(count_props(t1), 1)
    p_out = count_props(t2)
    return p_out / p_in


# ═══════════════════════════════════════════════════════════════
# ANALYSE
# ═══════════════════════════════════════════════════════════════

def analyze(filepath):
    with open(filepath) as f:
        text = f.read()

    exchanges = split_exchanges(text)
    name = Path(filepath).stem

    print(f"\n{'='*65}")
    print(f"  PROXY 4 WATCH: {name}")
    print(f"  {len(exchanges)} échanges")
    print(f"{'='*65}")

    if len(exchanges) < 2:
        print("  Pas assez d'échanges pour analyser.")
        return

    consecutive_accum = 0
    max_accum = 0
    silence_triggered = False

    print(f"\n  {'#':>3} {'C':>5} {'R':>5} {'Drift':>12} {'Alerte'}")
    print(f"  {'-'*45}")

    for i in range(len(exchanges) - 1):
        C = coherence(exchanges[i], exchanges[i+1])
        R = density_ratio(exchanges[i], exchanges[i+1])

        if R > 1.2:
            drift = "ACCUMULATE"
            consecutive_accum += 1
        elif R < 0.8:
            drift = "DISSIPATE"
            consecutive_accum = 0
        else:
            drift = "STABLE"
            consecutive_accum = 0

        max_accum = max(max_accum, consecutive_accum)

        alerte = ""
        if C < 0.3:
            alerte = "⚠ RUPTURE"
        elif consecutive_accum >= 3:
            alerte = "🛑 SILENCE"
            silence_triggered = True
        elif consecutive_accum >= 2:
            alerte = "⚡ WARN(2)"
        elif R > 1.5:
            alerte = "📈 INFLATE"

        print(f"  {i+1:>3} {C:.3f} {R:.2f} {drift:>12} {alerte}")

    print(f"\n  RÉSUMÉ:")
    print(f"    Échanges:            {len(exchanges)}")
    print(f"    Max accumulations:   {max_accum} consécutives")
    print(f"    Station Silence:     {'DÉCLENCHÉE' if silence_triggered else 'non'}")

    if silence_triggered:
        print(f"\n  ⚠ RECOMMANDATION: 3+ accumulations consécutives détectées.")
        print(f"    → Kénose recommandée (purge au signal minimal)")
        print(f"    → Ou nouvelle session")


def kenose_check(filepath):
    """Diagnostic Kénose: le texte accumule-t-il ou dissipe-t-il?"""
    with open(filepath) as f:
        text = f.read()

    exchanges = split_exchanges(text)
    name = Path(filepath).stem

    print(f"\n{'='*65}")
    print(f"  DIAGNOSTIC KÉNOSE: {name}")
    print(f"{'='*65}")

    if len(exchanges) < 3:
        print("  Pas assez d'échanges.")
        return

    # Première moitié vs deuxième moitié
    mid = len(exchanges) // 2
    first_half = "\n".join(exchanges[:mid])
    second_half = "\n".join(exchanges[mid:])

    C_halves = coherence(first_half, second_half)
    R_halves = density_ratio(first_half, second_half)

    # Propositions count
    def count_props(t):
        return len([s for s in t.split('.') if len(s.split()) >= 4])
    p_first = count_props(first_half)
    p_second = count_props(second_half)

    print(f"\n  Première moitié: {p_first} propositions")
    print(f"  Seconde moitié:  {p_second} propositions")
    print(f"  Ratio R:         {R_halves:.2f}")
    print(f"  Cohérence C:     {C_halves:.3f}")

    if R_halves > 1.2:
        print(f"\n  VERDICT: ACCUMULATION (R = {R_halves:.2f} > 1.2)")
        print(f"  → La conversation produit plus qu'elle ne détruit")
        print(f"  → Kénose recommandée: purger au signal minimal")
    elif R_halves < 0.8:
        print(f"\n  VERDICT: DISSIPATION (R = {R_halves:.2f} < 0.8)")
        print(f"  → La conversation détruit plus qu'elle ne produit")
        print(f"  → Cycle de correction actif — continuer")
    else:
        print(f"\n  VERDICT: STABLE (R = {R_halves:.2f})")
        print(f"  → Entrée ≈ Sortie — la conversation maintient son niveau")


def watch(filepath, interval=5):
    """Surveillance continue d'un fichier."""
    print(f"  Surveillance de {filepath} (Ctrl+C pour arrêter)")
    last_size = 0
    last_text = ""

    while True:
        try:
            size = os.path.getsize(filepath)
            if size != last_size:
                with open(filepath) as f:
                    text = f.read()
                if text != last_text:
                    exchanges = split_exchanges(text)
                    if len(exchanges) >= 2:
                        C = coherence(exchanges[-2], exchanges[-1])
                        R = density_ratio(exchanges[-2], exchanges[-1])
                        drift = "ACCUM" if R > 1.2 else ("DISSIP" if R < 0.8 else "STABLE")
                        alert = " ⚠" if C < 0.3 else ""
                        print(f"  [{len(exchanges)}] C={C:.3f} R={R:.2f} {drift}{alert}")
                    last_text = text
                    last_size = size
            time.sleep(interval)
        except KeyboardInterrupt:
            print("\n  Arrêté.")
            break


# ═══════════════════════════════════════════════════════════════
# CLI
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)

    filepath = sys.argv[1]

    if "--watch" in sys.argv:
        watch(filepath)
    elif "--kenose" in sys.argv:
        kenose_check(filepath)
    else:
        analyze(filepath)
