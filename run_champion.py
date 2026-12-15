#!/usr/bin/env python3
"""Champion 29 agents bras 2 (173 espèces) : contrôles class ET family
(deux loupes, jamais fusionnées), cibles = tous les autres flux,
contexte FULL, ablation par BLOC-TRAIT (adaptation minimale nommée au
protocole gelé : ablation flux = 47 424 analyze ≈ 18 h), ajout flux peu
communs. katz27 primaire, agents28 témoin, mêmes résultats.
Checkpoints par (contrôle, cible). PYTHONHASHSEED=0 requis."""
import importlib.util, json, sys, time
from pathlib import Path
import numpy as np, pandas as pd

BASE = Path(__file__).parent
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod
    spec.loader.exec_module(mod); return mod

m2 = load("m2", BASE / "Universal-Log-V8-11-3-Agents-Monolith-tension-grammar.py")
df = pd.read_csv(BASE / "data/mushrooms_173_encoded.csv")
UNCOMMON = ["rarete_moyenne", "nb_modalites_rares", "entropie_rang"]
COLS = [c for c in df.columns if c not in UNCOMMON]
CONTROLS = ["class", "family"]
BLOCKS = json.loads((BASE / "data/mapping_encodage.json").read_text())["blocs_trait_vers_flux"]
FLUX_TO_BLOCK = {f: b for b, cols in BLOCKS.items() for f in cols}
OUT = BASE / "results/champion"; OUT.mkdir(parents=True, exist_ok=True)
orch = m2.MultiAgentOrchestrator(max_workers=1)

def analyze_ctx(control, target, context, tag):
    y = df[target].values.astype(float)
    X = (df[context].values.astype(float) if context
         else np.zeros((len(y), 0)))
    residual = m2._tg_ridge_residual(y, X)
    seed = 42 + abs(hash(control + target + tag)) % 1000
    hv = orch.analyze(residual, n_surrogates=33, surrogate_mode="iaaft",
                      seed=int(seed))
    k27 = m2.compute_maxT_global_pvalue(
        hv.results, orch.agents, n_surrogates_requested=33, alpha=0.03,
        exclude_boundary_sensitive=True)
    a28 = m2.compute_maxT_global_pvalue(
        hv.results, orch.agents, n_surrogates_requested=33, alpha=0.03,
        exclude_boundary_sensitive=False)
    return {"control": control, "target": target, "context": tag,
            "n_context": len(context), "n_points": len(y),
            "dsat": hv.d_sat, "dcrit": hv.d_crit,
            "ddiv": hv.d_div, "dnull": hv.d_null_score,
            "tension_gap": hv.tension_gap,
            "regime_signature": str(hv.regime_signature),
            "p_maxT_agents28": hv.p_maxT_global,
            "p_maxT_agents28_recomputed": a28.get("p_maxT_global"),
            "driver_agents28": a28.get("driver_agent"),
            "p_maxT_katz27": k27.get("p_maxT_global"),
            "driver_katz27": k27.get("driver_agent"),
            "agents_tested_katz27": k27.get("agents_tested"),
            "retention_katz27": k27.get("surrogate_retention_ratio")}

def run_target(control, target):
    context = [c for c in COLS if c not in (control, target)]
    rows = [analyze_ctx(control, target, context, "FULL")]
    # ablation par bloc-trait : chaque bloc autre que contrôle et cible ;
    # si la cible est l'autre contrôle, tous les blocs traits sont retirés
    # un par un. Le bloc de la cible n'est jamais retiré (la cible y vit).
    for block, cols in BLOCKS.items():
        if block in (control, FLUX_TO_BLOCK[target]):
            continue
        removed = [c for c in cols if c in context]
        if not removed:
            continue
        rows.append(analyze_ctx(control, target,
                                [c for c in context if c not in removed],
                                f"REMOVED_BLOCK_{block}"))
    for u in UNCOMMON:
        rows.append(analyze_ctx(control, target, context + [u], f"ADD_{u}"))
    rows.append(analyze_ctx(control, target, context + UNCOMMON, "ADD_ALL"))
    return pd.DataFrame(rows)

def main():
    t0 = time.time()
    parts = []
    for control in CONTROLS:
        for target in COLS:
            if target == control:
                continue
            ck = OUT / f"ctrl_{control}__cible_{target}.csv"
            if ck.exists():
                parts.append(pd.read_csv(ck))
                continue
            r = run_target(control, target)
            r.to_csv(ck, index=False)
            parts.append(r)
            print(f"[champion] {control} × {target} : {len(r)} signatures, "
                  f"{time.time()-t0:.0f}s écoulées", flush=True)
    allr = pd.concat(parts, ignore_index=True)
    allr.to_csv(BASE / "results/champion_signatures.csv", index=False)
    print(f"[champion] TERMINÉ : {len(allr)} signatures", flush=True)

if __name__ == "__main__":
    main()
