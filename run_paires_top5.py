#!/usr/bin/env python3
"""Paires ordre 2 sélectionnées bras 2 : top-5 pivots flux par cible,
sous chaque contrôle (class, family). Sélection nommée au protocole.
Checkpoints par (contrôle, cible). PYTHONHASHSEED=0 requis."""
import importlib.util, itertools, sys
from pathlib import Path
import numpy as np, pandas as pd

BASE = Path(__file__).parent
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod
    spec.loader.exec_module(mod); return mod

m1 = load("m1", BASE / "Universal-Log-V8-11-3-Agents-Monolith-tension-grammar-1.py")
df = pd.read_csv(BASE / "data/mushrooms_173_encoded.csv")
UNCOMMON = ["rarete_moyenne", "nb_modalites_rares", "entropie_rang"]
COLS = [c for c in df.columns if c not in UNCOMMON]
CONTROLS = ["class", "family"]
OUT = BASE / "results/paires"; OUT.mkdir(parents=True, exist_ok=True)
sig = pd.read_csv(BASE / "results/moteur1_rotations_signatures.csv")

def run_target(control, target):
    sub = sig[sig.control == control]
    full = sub[sub.context == "FULL"].set_index("target").verdict
    d = df.sort_values(control, kind="mergesort")
    rem = sub[(sub.target == target) &
              sub.context.str.startswith("REMOVED_")].copy()
    rem["removed"] = rem.context.str[len("REMOVED_"):]
    rem["changed"] = rem.verdict != full[target]
    rem = rem.sort_values(["changed", "z_null"], ascending=[False, False])
    top5 = list(rem.removed.head(5))
    context = [c for c in COLS if c not in (control, target)]
    y = d[target].values.astype(float)
    rows = []
    for a, b in itertools.combinations(top5, 2):
        ctx = [c for c in context if c not in (a, b)]
        X = d[ctx].values.astype(float)
        residual = m1._tg_ridge_residual(y, X)
        seed = 42 + abs(hash(control + target + f"PAIR_{a}_{b}")) % 1000
        s = m1._tg_contextual_signature(residual, n_permutations=100, seed=seed)
        verdict = m1._tg_verdict(s, len(y))
        rows.append({"control": control, "target": target, "flux1": a,
                     "flux2": b, "verdict_full": full[target],
                     "verdict_pair": verdict,
                     "changed_pair": verdict != full[target]})
    return pd.DataFrame(rows), top5

def main():
    parts = []
    for control in CONTROLS:
        for target in COLS:
            if target == control:
                continue
            ck = OUT / f"ctrl_{control}__cible_{target}.csv"
            if ck.exists():
                parts.append(pd.read_csv(ck))
                continue
            r, top5 = run_target(control, target)
            r.to_csv(ck, index=False)
            parts.append(r)
            print(f"[paires] {control} × {target} : top5 {top5}", flush=True)
    out = pd.concat(parts, ignore_index=True)
    out.to_csv(BASE / "results/moteur1_paires_top5.csv", index=False)
    print(f"[paires] TERMINÉ : {len(out)} paires, "
          f"taux changement {out.changed_pair.mean():.3f}", flush=True)

if __name__ == "__main__":
    main()
