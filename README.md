# Champignons, bras 2 — 173 espèces × champion katz27 + grammaire de tension contextuelle

Campagne du 8 décembre 2026 (protocole gelé avant le premier run ; go de
Zackary Drasse-Ménard : 7 déc. « Les deux, champion d'abord », confirmé
8 déc. « Publie dans un nouveau dépôt dédié, puis lance les 173
espèces »). Dataset primaire UCI 848 : 173 espèces, 23 familles, une
ligne par espèce. Deux loupes, jamais fusionnées : **class** et
**family** comme contrôles. Encodage gelé R1 (min, max, largeur par
métrique, aucune valeur fabriquée) + E1 (binaire par modalité, nombre
de modalités, indicateur `__manquant`) : 151 flux traits + 3 flux peu
communs dérivés. Moteur 1 (4 piliers, permutations par blocs ×100) en
rotations contrôle×cible, ablation un-par-un, ajout des peu communs,
paires top-5 ; moteur 2 champion UNIVERSAL_LOG v8.11.3 (29 agents,
33 IAAFT), **katz27 primaire, agents28 témoin, jamais fusionnés**.
Descriptif seulement, aucun claim FWER (n = 173).

## Verdict (détail : RAPPORT_COMPLET.md)

58 064 évaluations gelées exactes (moteur 1 : 47 424 ; paires : 3 040 ;
champion : 7 600), 0 run perdu, redémarrages absorbés par checkpoints
(914 checkpoints individuels : 306 moteur 1, 304 paires, 304 champion).

- Ablation moteur 1 : **5,6 %** de verdicts changés sous class
  (1 281/22 952), **2,8 %** sous family (632/22 952) — sous le bras 1
  (10,2 %) et le global du 6 décembre (10,1 %) : le grain est plus fin,
  la moitié des cibles est inerte sous chaque loupe (76/152 et 79/152).
- Ajout des 3 flux peu communs (ADD_ALL) : **11,8 %** de verdicts
  changés (36/304, deux loupes confondues), au-dessus du taux de
  retrait — l'asymétrie ajout > retrait est reproduite une 3e fois.
- Champion, ablation par bloc : **14,2 %** class (432/3 040),
  **16,3 %** family (496/3 040). FULL : 135/152 nuls sous chaque
  loupe ; significatifs FULL katz27 à α = 0,03 : **9 sous class,
  4 sous family**, tous à p = 0,0294, le plancher de résolution.
- Katz pilote le MaxT agents28 dans 2,5 % (class) / 3,2 % (family)
  des signatures ; significatifs katz27 contre agents28 : 121 contre
  102 sous class (gain net : ici l'exclusion révèle, elle ne retire
  pas d'inflation), 116 contre 107 sous family.
- Concordance des moteurs : 84,7 % class, 84,0 % family, portée par
  les doubles nuls — 0 double structure sous class : les moteurs
  s'accordent sur le vide, pas sur la structure.
- Pivots : `season` est le pivot bloc de tête sous family (21,1 %) ;
  les pivots moteur 1 de tête sont les indicateurs `__manquant` — la
  structure des manquants du guide parle, à lire comme telle.
  Correction nommée : `season__s` = présent au **printemps**
  (s = spring), pas en été.

Le fait le plus solide est le même qu'aux campagnes précédentes :
ajouter au contexte des informations peu communes change la
conclusion plus souvent que retirer une information ordinaire. Le
reste est descriptif : on cartographie, on ne prédit rien.

## Provenance (complète : PROVENANCE.md)

Wagner, Heider & Hattab (2021), « Mushroom data creation, curation,
and simulation to support classification tasks », *Scientific
Reports* 11, 8134, DOI 10.1038/s41598-021-87602-3. UCI Machine
Learning Repository, dataset n° 848 « Secondary Mushroom », DOI
10.24432/C5FP5Q, miroir CC BY 4.0. Le primaire : 173 espèces
(236 extraites, 63 exclues), profils **curatés** depuis le guide
« Mushrooms and Toadstools » (Patrick Hardin, Zondervan, 1999) —
**pas des spécimens mesurés** : chaque trait nominal porte l'ensemble
des valeurs possibles de l'espèce dans le guide, chaque métrique un
range écrit. Couleurs et formes = mots humains du guide, aucune
mesure instrumentale, chimique ou spectrale. Le secondaire simulé
(61 069 lignes) est **exclu** de ce bras, nommé dans PROVENANCE.md.
77 comestibles certains / 96 vénéneux ou inconnus. Limites nommées au
rapport : n = 173, 9 traits à manquants massifs (veil-type 94,8 %),
ranges et ensembles du guide, fréquences des peu communs calculées
sur tout l'échantillon (nommé, descriptif).

## Contenu

- `RAPPORT_COMPLET.md` (28 694 mots, 69 pages en PDF) : le rapport de
  référence, version la plus claire et la plus détaillée — guide de
  lecture, glossaire, données et instrument en profondeur, tableaux
  complets, quatre études de cas, FAQ, reproduction pas à pas.
  `RAPPORT_CLAIR.md` et `RAPPORT.md` (original dense) sont conservés :
  aucun chiffre n'a été enlevé entre versions, aucun résultat changé.
  PDF : `Champignons_173_especes_Rapport_complet.pdf` (référence),
  `Champignons_173_especes_Rapport_clair.pdf`,
  `Champignons_173_especes_Rapport.pdf` (original).
- `PROTOCOLE.md` (gelé avant les runs), `PROVENANCE.md`,
  `analyse_resultats.json`, `campaign.log`.
- `data/` : `mushrooms_173_encoded.csv` (173 lignes, 156 flux),
  `mapping_encodage.json`. `data_raw/` : le téléchargement UCI
  d'origine (`uci848.zip`, `MushroomDataset/` primaire + secondaire
  exclu, métadonnées).
- `results/` : les trois CSV de signatures agrégées (47 424 + 3 040 +
  7 600 lignes) et les 914 checkpoints individuels
  (`results/moteur1/`, `results/paires/`, `results/champion/`) — la
  matière première, rien n'est gardé en local seulement.
- `figures/` : 3 figures du rapport. Code à la racine, comme pendant
  la campagne : `preparer_donnees.py`, `run_moteur1_rotations.py`,
  `run_paires_top5.py`, `run_champion.py`, `analyse_resultats.py`,
  `build_rapport.py`, `build_rapport_clair.py`,
  `build_rapport_complet.py`, `run_campaign.sh`, et les deux moteurs
  copiés tels quels du bras 1
  (`Universal-Log-V8-11-3-Agents-Monolith-tension-grammar.py` champion,
  `...-1.py` moteur 1) — aucun code moteur modifié. Seule adaptation
  de publication : la ligne `cd` de `run_campaign.sh` pointe sur le
  dossier du script au lieu d'un chemin local absolu ; la logique de
  campagne est identique.
- `MANIFEST_SHA256.txt` : hachage SHA-256 de chaque fichier publié
  (le manifeste ne se hache pas lui-même).
- Release `v1.0` : archive zip complète de la campagne, hachage
  affiché par GitHub à la publication.

## Reproduire

1. Données : `data/mushrooms_173_encoded.csv` (173 espèces, 156 flux),
   encodage dans `data/mapping_encodage.json` ; régénérable par
   `preparer_donnees.py` depuis `data_raw/`.
2. `PYTHONHASHSEED=0 bash run_campaign.sh` dans ce dossier (reprenable
   par checkpoints : moteur 1 → paires → champion, chaque étape sautée
   si son CSV existe ; supprimer un CSV relance son étape).
3. `python3 analyse_resultats.py` régénère `analyse_resultats.json` ;
   `python3 build_rapport_complet.py` régénère le PDF de référence.
4. Vérifier : comptes 47 424 + 3 040 + 7 600 = 58 064 ; hachages des
   trois CSV de signatures et des données contre `analyse_resultats.json`
   et `MANIFEST_SHA256.txt`.

PDF de référence SHA-256 :
`1c78650fa0925cfcbb174586d60818549ae5ea542a463eed1531ffb0adf72c86`.

Aucune licence choisie à ce jour pour ce travail ; les données UCI
848 sont CC BY 4.0 (voir PROVENANCE.md).

---

# Mushrooms, arm 2 — 173 species × katz27 champion + contextual tension grammar (EN)

Campaign of 8 December 2026, protocol frozen before the first run.
Primary UCI dataset 848: 173 species, 23 families, one row per
species. Two loupes, never merged: **class** and **family** as
controls. Frozen encoding R1 (min, max, width per metric, no invented
value) + E1 (one binary per modality, modality count, `__manquant`
missing indicator): 151 trait fluxes + 3 derived uncommon fluxes.
Engine 1 (4 pillars, block permutations ×100) in control×target
rotations, one-by-one ablation, uncommon-flux addition, top-5 pairs;
engine 2 champion UNIVERSAL_LOG v8.11.3 (29 agents, 33 IAAFT),
**katz27 primary, agents28 witness, never merged**. Descriptive
only, no FWER claim (n = 173).

58,064 frozen evaluations exact (engine 1: 47,424; pairs: 3,040;
champion: 7,600), 0 runs lost, 914 individual checkpoints. Engine-1
ablation changes the verdict in 5.6% under class, 2.8% under family —
below arm 1 (10.2%) and the 6 December global (10.1%), the grain is
finer, half the targets inert under each loupe. Adding the uncommon
fluxes changes 11.8% — the addition-over-removal asymmetry reproduced
a third time. Champion block ablation: 14.2% / 16.3%; FULL 135/152
nulls per loupe; significant katz27 FULL: 9 under class, 4 under
family, all at p = 0.0294, the resolution floor. Katz drives the
agents28 MaxT in 2.5% / 3.2%; significant signatures 121 vs 102
(class) — here the exclusion reveals rather than removing inflation.
Engine concordance 84.7% / 84.0%, carried by double nulls, 0 double
structure under class. Season is the family head pivot (21.1%);
engine-1 head pivots are the `__manquant` missing indicators — the
guide's missingness structure speaking, to be read as such.

Provenance: Wagner, Heider & Hattab (2021), *Scientific Reports* 11,
8134; UCI dataset 848 (DOI 10.24432/C5FP5Q, CC BY 4.0 mirror).
Curated Hardin (1999) guide profiles, **not measured specimens**;
the simulated secondary set (61,069 rows) is excluded and named.
Full provenance, limits and step-by-step reproduction in
`PROVENANCE.md` and `RAPPORT_COMPLET.md` (French). No licence chosen
yet for this work; UCI 848 data are CC BY 4.0.
