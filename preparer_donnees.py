#!/usr/bin/env python3
"""Encodage gelé bras 2 (173 espèces) — décisions R1 + E1.

R1 : chaque métrique en range -> trois flux min, max, largeur (max-min).
     Valeur unique dans le fichier (= moyenne selon primary_data_meta.txt) :
     min = max = valeur écrite, largeur = 0, nommé au protocole (aucune
     valeur fabriquée : la seule valeur écrite est reprise telle quelle).
E1 : chaque trait nominal ensembliste -> un flux binaire par modalité
     observée (présente=1, absente=0) + flux nombre de modalités.
     Trait manquant : toutes modalités 0, nombre 0, PLUS flux indicateur
     `<trait>__manquant` = 1 (sinon manquant et absent seraient confondus,
     information jetée). Indicateur seulement si manquants > 0.
class : p=0, e=1 (ordre d'apparition, comme bras 1). family : code par
ordre d'apparition (23 familles), un seul flux catégoriel. name : EXCLU
(identifiant unique), gardé dans le fichier d'encodage pour traçabilité.
Flux peu communs : mêmes définitions que bras 1, adaptées ensembliste —
fréquences de présence des modalités sur les 173 espèces, calculées sur
les 17 traits nominaux seulement (aucune information de class/family) :
rarete_moyenne = moyenne de -log10(fréquence) sur les modalités présentes ;
nb_modalites_rares = nombre de modalités présentes de fréquence < 5 % ;
entropie_rang = -moyenne(p*log p) sur les modalités présentes.
Trait manquant : ne contribue aucune modalité, nommé.
"""
import csv, json, math, re
from collections import Counter, OrderedDict
from pathlib import Path

BASE = Path(__file__).parent
SRC = BASE / "data_raw/MushroomDataset/primary_data.csv"
rows = list(csv.DictReader(open(SRC), delimiter=";"))
assert len(rows) == 173, len(rows)

NOMINAL = ["cap-shape", "Cap-surface", "cap-color", "does-bruise-or-bleed",
           "gill-attachment", "gill-spacing", "gill-color", "stem-root",
           "stem-surface", "stem-color", "veil-type", "veil-color",
           "has-ring", "ring-type", "Spore-print-color", "habitat", "season"]
METRIC = ["cap-diameter", "stem-height", "stem-width"]

def parse_set(v):
    v = v.strip()
    if not v:
        return None
    return [x.strip() for x in v.strip("[]").split(",") if x.strip()]

def parse_range(v):
    nums = [float(x) for x in re.findall(r"[\d.]+", v)]
    assert 1 <= len(nums) <= 2, v
    return (nums[0], nums[0]) if len(nums) == 1 else (nums[0], nums[1])

# modalités observées, ordre d'apparition
modalities = {}
for t in NOMINAL:
    seen = []
    for r in rows:
        s = parse_set(r[t])
        if s:
            for m in s:
                if m not in seen:
                    seen.append(m)
    modalities[t] = seen

families = []
for r in rows:
    if r["family"] not in families:
        families.append(r["family"])

# fréquences de présence (peu communs)
freq = {}
for t in NOMINAL:
    c = Counter()
    for r in rows:
        s = parse_set(r[t])
        if s:
            for m in set(s):
                c[m] += 1
    for m in modalities[t]:
        freq[(t, m)] = c[m] / len(rows)

out_rows = []
blocks = OrderedDict()  # trait -> flux
blocks["class"] = ["class"]
blocks["family"] = ["family"]
for t in NOMINAL:
    cols = [f"{t}__{m}" for m in modalities[t]] + [f"{t}__nb_modalites"]
    if any(parse_set(r[t]) is None for r in rows):
        cols.append(f"{t}__manquant")
    blocks[t] = cols
for t in METRIC:
    blocks[t] = [f"{t}__min", f"{t}__max", f"{t}__largeur"]

for r in rows:
    o = OrderedDict()
    o["class"] = 0 if r["class"] == "p" else 1
    o["family"] = families.index(r["family"])
    present = []  # (trait, modalité) pour peu communs
    for t in NOMINAL:
        s = parse_set(r[t])
        for m in modalities[t]:
            o[f"{t}__{m}"] = 1 if (s and m in s) else 0
        o[f"{t}__nb_modalites"] = len(s) if s else 0
        if f"{t}__manquant" in blocks[t]:
            o[f"{t}__manquant"] = 1 if s is None else 0
        if s:
            present += [(t, m) for m in set(s)]
    for t in METRIC:
        lo, hi = parse_range(r[t])
        o[f"{t}__min"], o[f"{t}__max"] = lo, hi
        o[f"{t}__largeur"] = hi - lo
    ps = [freq[k] for k in present]
    o["rarete_moyenne"] = sum(-math.log10(p) for p in ps) / len(ps)
    o["nb_modalites_rares"] = sum(1 for p in ps if p < 0.05)
    o["entropie_rang"] = -sum(p * math.log(p) for p in ps) / len(ps)
    out_rows.append(o)

cols = list(out_rows[0].keys())
with open(BASE / "data/mushrooms_173_encoded.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader(); w.writerows(out_rows)

encoding = {
    "source": "data_raw/MushroomDataset/primary_data.csv",
    "decisions": {"R1": "min/max/largeur par métrique; valeur unique = moyenne écrite reprise min=max, largeur 0",
                  "E1": "binaire par modalité + nb_modalites + indicateur manquant si manquants>0"},
    "class": {"p": 0, "e": 1},
    "family_ordre_apparition": {fam: i for i, fam in enumerate(families)},
    "modalites_ordre_apparition": modalities,
    "blocs_trait_vers_flux": blocks,
    "flux_peu_communs": ["rarete_moyenne", "nb_modalites_rares", "entropie_rang"],
    "n_lignes": len(out_rows),
    "n_flux_total": len(cols),
    "n_flux_traits": len(cols) - 2 - 3,
    "noms_exclus_identifiant": [r["name"] for r in rows],
}
with open(BASE / "data/mapping_encodage.json", "w") as f:
    json.dump(encoding, f, indent=1, ensure_ascii=False)
print(f"lignes {len(out_rows)} flux total {len(cols)} flux traits {len(cols)-5}")
for t, c in blocks.items():
    print(t, len(c))
