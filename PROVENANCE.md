# Provenance — Champignons bras 2 : dataset primaire 173 espèces (8 déc. 2026)

Écrit avant tout run, selon la règle permanente du 27 octobre 2026.
Go de Zackary : 7 déc. 2026 « Les deux, champion d'abord », confirmé
8 déc. 2026 « Publie dans un nouveau dépôt dédié, puis lance les
173 espèces » (publication du bras 1 séparée).

## Source

- Article : Wagner, Heider & Hattab (2021), « Mushroom data creation,
  curation, and simulation to support classification tasks »,
  *Scientific Reports* 11, 8134, DOI 10.1038/s41598-021-87602-3.
- Dépôt : UCI Machine Learning Repository, dataset n° 848
  « Secondary Mushroom », DOI dataset 10.24432/C5FP5Q,
  https://archive.ics.uci.edu/dataset/848/secondary+mushroom+dataset
  (page relue le 8 déc. 2026 ; API UCI relue le même jour : créateurs
  Dennis Wagner, D. Heider, Georges Hattab ; dernière mise à jour
  10 avril 2024).
- Licence du miroir UCI : **CC BY 4.0** (Creative Commons Attribution 4.0
  International), vérifiée dans le HTML de la page UCI le 8 déc. 2026.
- Téléchargement le 8 déc. 2026 depuis
  https://archive.ics.uci.edu/static/public/848/secondary+mushroom+dataset.zip
  → `data_raw/uci848.zip`, SHA-256
  `722ccc235bdcb3316cf02f78d0389f2b0c8d2e32822b1a951dfa910ac82959a1`,
  contenant `MushroomDataset.zip` (SHA-256
  `4dabd74cdd66a97accceedf831c71ec84d155a8cd80f336969c09f947fe8bb80`),
  contenant :
  - `MushroomDataset/primary_data.csv`, SHA-256
    `3b17b673a568cb0c9181f6c8dfcbaf73c5697da32a7a9a73ee635668f0992b6d` ;
  - `MushroomDataset/primary_data_meta.txt`, SHA-256
    `449ca0bf55fc2947f568658b25e1dbd44583eb516e75bd2ab16c40cb92e040d6` ;
  - `MushroomDataset/secondary_data.csv`, SHA-256
    `c0eb333df5747171cfc4356c966434b4e9ba1f099c4a0aa2c27f545853e6d203` —
    **EXCLU de ce bras, nommé** : 61 069 lignes simulées (353 par espèce),
    corrélations nominales ignorées et covariance quantitative supposée
    par les auteurs ; jamais des spécimens mesurés.
  - `MushroomDataset/secondary_data_meta.txt`, SHA-256
    `c8d84ad4180a3324d70f38e6b9db2e45178ef8b1754ab40fd7dc2b793dd0f45e`.

## Nature des lignes

- Le primaire : **173 espèces** (236 extraites du guide, 63 exclues),
  **23 familles**, une ligne par espèce. Profils **curatés** depuis le
  guide « Mushrooms and Toadstools » (Patrick Hardin, Zondervan, 1999,
  3e éd. selon l'article ; métadonnées du fichier datées 5 sept. 2020,
  auteur Dennis Wagner). **Pas des spécimens mesurés** : chaque trait
  nominal porte l'ENSEMBLE des valeurs possibles de l'espèce dans le
  guide (ex. cap-shape = [x, f]), chaque métrique un RANGE de tailles
  écrites dans le guide. Couleurs, odeurs (absente ici), formes = mots
  humains du guide ; aucune mesure instrumentale, chimique ou spectrale.
- Classe : e = comestible certain, p = vénéneux certain OU comestibilité
  inconnue/non recommandée (fusionnée dans p par les auteurs).
  Effectifs vérifiés : **77 e / 96 p**.
- Familles vérifiées (23) : Tricholoma 43, Russula 27, Bolete 14,
  Ink Cap 13, Cortinarius 11, Amanita 8, Wax Gill 8, Stropharia 8,
  Entoloma 7, Bracket Fungi 7, Mushroom 5, Lepiota 3, Bolbitius 3,
  Paxillus 3, Chanterelle 3, Pluteus 2, Oyster Mushroom 2, et 6 familles
  à 1 espèce (Crepidotus, Hydnum, Ear-Pick, Saddle-Cup, Morel,
  Jelly Discs). `name` = nom commun anglais, unique par ligne (173/173),
  EXCLU comme identifiant, jamais un flux.

## Colonnes et manquants vérifiés (8 déc. 2026, sur le fichier)

23 colonnes : family, name, class + 17 traits nominaux ensemblistes +
3 métriques. Séparateur `;`. Manquants par colonne (sur 173) :
veil-type 164 (94,8 %), Spore-print-color 155 (89,6 %), veil-color 152
(87,9 %), stem-root 146 (84,4 %), stem-surface 108 (62,4 %),
gill-spacing 71 (41,0 %), Cap-surface 40 (23,1 %), gill-attachment 28
(16,2 %), ring-type 7 (4,0 %) ; toutes les autres 0.
Métriques : cap-diameter (cm) 172 ranges + 1 valeur unique ;
stem-height (cm) 170 + 3 ; stem-width (mm) 162 + 11. Selon
`primary_data_meta.txt` : deux valeurs = min max, **une valeur =
moyenne**. Aucun range inversé. Modalités observées hors liste des
métadonnées : Cap-surface « d » (18 espèces) et stem-root « f »
(3 espèces) — gardées telles quelles, nommées. veil-type : seule la
modalité « u » observée (9 espèces).

## Encodage (décisions gelées R1 + E1, voir PROTOCOLE.md)

Produit par `preparer_donnees.py` (SHA-256
`88567c5a3cb439c45b4d6611a8c75ffbcfcfb076ce735b749973dac461f32e10`) :
- `data/mushrooms_173_encoded.csv`, SHA-256
  `7ecb60be8f07ce9d27c8d3b0156b292d0f49117aa662b9e1c2c4683c9fd59024` :
  173 lignes, 156 flux (class, family, 151 flux traits, 3 flux peu
  communs dérivés).
- `data/mapping_encodage.json`, SHA-256
  `2a68916baa8c2e5eecbceb99d4d3fb823cc50fd008094f8e3a8359ac2d1b6060` :
  modalités par ordre d'apparition, blocs trait→flux, noms exclus.
- R1 : min, max, largeur (max−min) par métrique ; valeur unique
  (moyenne écrite) reprise min = max = valeur, largeur 0 — aucune
  valeur fabriquée.
- E1 : binaire par modalité observée + nombre de modalités par trait +
  indicateur `__manquant` pour les 9 traits à manquants (sinon manquant
  et absent confondus). class p=0, e=1 ; family code par ordre
  d'apparition (23 valeurs), un seul flux catégoriel.
- Flux peu communs dérivés (mêmes définitions que bras 1, adaptées
  ensembliste) : fréquences de présence des modalités sur les 173
  espèces, 17 traits nominaux seulement, aucune information de
  class/family, mais fréquences calculées sur tout l'échantillon :
  nommé, descriptif.
- Ordre des lignes : ordre des espèces dans le fichier primaire,
  arbitraire, nommé — moteur 1 trie par l'axe de contrôle, moteur 2
  garde l'ordre du fichier.

## Moteurs

Copiés tels quels du bras 1 (`~/workspace/mushroom-tension/`, eux-mêmes
de la campagne du 6 décembre, dépôt public
FindPrint/universal-log-tension-grammar) : moteur 1
`Universal-Log-V8-11-3-Agents-Monolith-tension-grammar-1.py` SHA-256
`eaf1a8b6da9a07010f7d944c2816f01c9bf707b0956d8d5769aace482351b291` ;
moteur 2 champion `Universal-Log-V8-11-3-Agents-Monolith-tension-grammar.py`
SHA-256 `6d1b7b6c0729aeec2e7b03f4dce81d74bbd1ba3830fae6926b921d66ca2271e6`.
Aucun code moteur modifié ; runners adaptés du bras 1, écrits ici.

## Ce qui manque

Spécimens mesurés, date/lieu par observation, chimie/VOC, microscopie
(spores), ADN, couleur mesurée (RVB/Lab/Munsell), odeur (variable
absente), flux physiques/biologiques ; 9 traits à manquants massifs
(dont veil-type 94,8 %) ; ranges et ensembles du guide, pas des mesures
par individu ; n = 173 espèces seulement.
