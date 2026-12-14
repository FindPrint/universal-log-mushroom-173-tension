# Champignons bras 2 — 173 espèces × champion katz27 + grammaire de tension — Rapport de campagne

**8 décembre 2026. Protocole gelé avant lancement** (`PROTOCOLE.md`, go de
Zackary : « Publie dans un nouveau dépôt dédié, puis lance les 173
espèces »). Provenance complète : `PROVENANCE.md`. Analyse :
`analyse_resultats.py` → `analyse_resultats.json`. Campagne descriptive :
**aucun claim FWER** (n = 173 < plancher calibré n ≥ 300), verdicts
discrets seulement, aucun score composite, deux loupes (class, family)
jamais fusionnées. Lignes = profils curatés d'espèces du guide Hardin
1999 via UCI 848 (Wagner, Heider & Hattab 2021, CC BY 4.0), ensembles et
ranges du guide, mots humains pour les couleurs, aucune mesure
instrumentale ; secondaire simulé exclu, nommé.

## Verdict

1. **Comptes gelés exacts, campagne complète.** Moteur 1 **47 424**,
   paires **3 040**, champion **7 600**, total **58 064** évaluations —
   exactement les comptes gelés au protocole. Lancée 8 déc. 06 h 01 EST,
   terminée 16 h 12 EST (« CAMPAGNE TERMINÉE » 21 h 12 UTC dans
   `campaign.log`) ; les redémarrages en cours de campagne ont été
   absorbés par les checkpoints (304 par étape, + 2 agrégats moteur 1),
   aucun run partiel compté, rien perdu.
2. **Moteur 1 : l'ablation d'un flux change beaucoup moins de verdicts
   qu'au bras 1 — mais le grain a changé, et la contextualité est
   concentrée, pas diffuse.** Loupe class : **5,6 %** (1 281/22 952) ;
   loupe family : **2,8 %** (632/22 952). Comparaisons nommées : bras 1
   global 10,2 %, bras 1 sous class 12,8 %, 12 systèmes du 6 décembre
   10,1 %. Ici le contexte FULL compte 151 flux pour n = 173 (bras 1 :
   21 flux, n = 357) et chaque trait est éclaté en flux binaires E1 :
   retirer 1 flux sur 151 dilue mécaniquement l'effet — ce n'est pas le
   même grain, le taux bas ne se lit pas comme « moins de structure ».
   La concentration le confirme : 76/152 cibles (class) et 79/152
   (family) ne changent sous **aucune** ablation, et les 5 cibles les
   plus sensibles portent 40,0 % des changements sous class
   (512/1 281 ; gill-color__p 76,8 %, stem-color__f 66,9 %,
   cap-diameter__min et stem-height__max 65,6 %).
3. **L'asymétrie ajout/retrait des peu communs se reproduit, plus forte
   encore.** Ajouter les trois flux peu communs dérivés (ADD_ALL) change
   **11,8 %** des verdicts moteur 1 sous chaque loupe (18/152 et
   18/152), contre 5,6 % et 2,8 % au retrait d'un flux. Un par un sous
   class : rarete_moyenne 18,4 %, entropie_rang 9,9 %,
   nb_modalites_rares 8,6 % (tous ajouts 12,2 %, 74/608) ; sous family :
   11,2 %, 7,2 %, 6,6 % (tous ajouts 9,2 %, 56/608). Bras 1 : ajout
   16,2 % contre retrait 10,2 % ; 6 décembre : ajout 13,8 % contre
   retrait 10,1 %. Champion : ADD_ALL 16,4 % (class, 25/152) et 15,1 %
   (family, 23/152), proche du bras 1 (14,8 %). Les peu communs
   comptent à l'ajout ici aussi, sous les deux loupes et les deux
   moteurs.
4. **Champion : l'ablation par bloc-trait change 14,2 % (class,
   432/3 040) et 16,3 % (family, 496/3 040) des verdicts** — à ne pas
   comparer directement au 10,4 % du bras 1, qui retirait un flux à la
   fois ; ici chaque retrait enlève tout un trait (jusqu'à 14 flux).
   Lecture interne au bras 2 : la loupe family est la plus contextuelle
   côté champion (16,3 % > 14,2 %) et la moins contextuelle côté
   moteur 1 (2,8 % < 5,6 %) — les deux moteurs ne classent pas les
   loupes dans le même ordre. Pivots bloc champion : stem-surface
   19,0 %, cap-color 18,7 %, Cap-surface 17,3 % (class) ; season
   21,1 %, veil-color 20,1 %, ring-type 19,0 % (family). Aucun pivot
   dominant : l'écart premier–huitième tient en ~4 points.
5. **Le champion dit plus en FULL qu'au bras 1, sans que cela devienne
   un claim.** Par loupe : 135/152 LINEAR_OR_STOCHASTIC_NULL, 15
   verdicts non nuls déterminables (class : 8 NONLINEAR_STRUCTURE, 7
   DIM_ANOMALY_VS_SURROGATE ; family : 7 et 8), 2
   INSUFFICIENT_VALID_SURROGATES (does-bruise-or-bleed__nb_modalites,
   has-ring__nb_modalites, les deux loupes). Significatifs FULL à
   α = 0,03 : **9 cibles en katz27 sous class** (Cap-surface__d,
   stem-root__r, stem-color__o, veil-type__manquant, ring-type__g,
   ring-type__e, Spore-print-color__n, season__s, cap-diameter__max ;
   8 en agents28) et **4 sous family** (gill-attachment__a,
   stem-root__r, ring-type__g, ring-type__f ; 2 en agents28), contre 0
   au bras 1. Tous ces p valent 0,0294 = 1/34, le premier pas de la
   grille IAAFT (33 substituts) : significatif au seuil, au bord de la
   grille, descriptif seulement à n = 173.
6. **Les flux quasi mesurés (métriques R1, season) sont visibles, pas
   dominants — et season est le plus fort des quatre.** Cibles FULL
   moteur 1 sous class : cap-diameter__min SATURATED, stem-height__max
   DIVERGENT (les 12 autres flux métriques/season NULL_CONTRADICTED) ;
   sous family : stem-height__min DIVERGENT. Côté champion sous class :
   cap-diameter__max significatif FULL (p = 0,0294, les deux variantes,
   verdict LINEAR_OR_STOCHASTIC_NULL) et season__s NONLINEAR_STRUCTURE
   significatif en katz27 seulement (p = 0,0294 contre 0,0588 en
   agents28). Pivots flux moteur 1 sous class : rangs 20 à 124 sur 153
   (stem-height__max 7,3 % rang 20, cap-diameter__max et season__s
   6,6 %), aucun dans le top 8, dominé par les indicateurs
   `__manquant` (gill-attachment__manquant 10,6 %, family 9,9 %,
   Cap-surface__manquant et ring-type__manquant 9,3 %). Pivots bloc
   champion : season premier sous family (21,1 %) et 15,0 % sous
   class ; cap-diameter, stem-height, stem-width entre 12,8 % et
   16,1 %, sous les pivots de tête. Réponse à la question gelée : les
   ranges et season ne renversent pas la lecture du bras 1 ; ils
   apparaissent comme cibles distinctes et, pour season, comme pivot
   de premier plan sous la loupe family.
7. **Katz pilote rarement, comme au bras 1 — mais son exclusion déplace
   les significatifs dans les deux sens, avec un gain net.** Katz pilote
   le MaxT agents28 dans 94/3 800 signatures sous class (**2,5 %**) et
   122/3 800 sous family (**3,2 %**), contre 11,7 % le 6 décembre et
   2,3 % au bras 1. Significatifs α = 0,03 sur 3 750 signatures valides
   par loupe (50 sans p, nommées) : class 102 en agents28 → **121 en
   katz27** (7 perdus, 26 gagnés) ; family 107 → **116** (16 perdus, 25
   gagnés). Au bras 1, l'exclusion ne changeait aucun significatif
   (18 = 18) ; ici elle en crée plus qu'elle n'en retire, p moyen plus
   bas en katz27 (0,469 contre 0,481 sous class). Descriptif : à
   n = 173, sous le plancher calibré, ce gain ne se lit ni comme
   inflation ni comme puissance — il dit que les deux variantes ne
   sont pas interchangeables sur ce système.
8. **Concordance des moteurs élevée en surface, presque uniquement par
   double nul.** Accord structure/nul par cible FULL : **84,7 % sous
   class** (127 accords, 23 désaccords, 2 indéterminées) et **84,0 %
   sous family** (126, 24, 2), contre 66,7 % au bras 1 et 86,9 % le
   6 décembre. Mais les accords sont 127 doubles nuls et **0 double
   structure** sous class (125 et 1 sous family : ring-type__m). Les
   désaccords vont dans les deux sens : sous class, 8 cibles non
   nulles moteur 1 sont nulles champion, 15 cibles nulles moteur 1
   sont non nulles champion. Pas d'inversion systématique ; chaque
   moteur voit une structure que l'autre absorbe, et ils ne se
   confirment presque jamais sur la même cible.
9. **Paires ordre 2 : annulation et flip partagé dominent, synergie
   pure rare.** Changement 16,1 % sous class (244/1 520) et 16,8 %
   sous family (255/1 520), sélection top-5 pivots nommée, taux gonflé
   par la sélection, non comparable aux paires neutres du 6 décembre
   (15,2 %) ; bras 1 : 22,7 %. Interactions contre retraits simples :
   class — invariant 1 002, annulation 274 (18,0 %), flip partagé 221
   (14,5 %), synergie pure 23 (1,5 %) ; family — invariant 1 036,
   annulation 229, flip partagé 233, synergie pure 22. Même profil
   qu'au bras 1 (annulation 21,8 %, synergie 3,2 %) : retirer deux
   pivots restaure souvent le verdict FULL.

## Exécution et comptes (vérifiés sur disque)

Campagne lancée 8 déc. 2026 06 h 01 EST, terminée 16 h 12 EST
(`[2026-12-08T21:12:43] CAMPAGNE TERMINÉE` dans `campaign.log`, heures
du journal en UTC), lanceur reprenable `run_campaign.sh` sous l'unité
systemd `mush173-campaign`, checkpoints par (contrôle, cible) :
moteur 1 304 fichiers + 2 agrégats par contrôle, paires 304, champion
304. Les redémarrages et relances en cours de campagne ont été absorbés
par la reprise sur checkpoints ; aucun run partiel compté. Comptes
exacts : moteur 1 **47 424** (304 FULL + 45 904 ablations + 1 216
ajouts), paires **3 040**, champion **7 600** (304 FULL + 6 080
ablations par bloc + 1 216 ajouts). Total **58 064** évaluations, les
comptes gelés au protocole. Données : 173 espèces, 23 familles, 151
flux traits + class + family, SHA-256 des données encodées
`7ecb60be…d59024` (chaîne complète dans `PROVENANCE.md`). Hachages des
résultats : moteur 1 `e7711b98…a9f7d9`, paires `6d1c4b8c…0aca6`,
champion `6dafd836…6a1d9` (complets dans `analyse_resultats.json`).

## Moteur 1 — détail

Verdicts FULL par loupe (152 cibles chacune) : class —
NULL_CONTRADICTED 144 (94,7 %), DIVERGENT 3, SATURATED 3,
TENSION_SPLIT 2 ; family — NULL_CONTRADICTED 141 (92,8 %), DIVERGENT 9,
SATURATED 2. Non nuls FULL sous class : cap-color__y et cap-shape__x et
stem-height__max DIVERGENT ; cap-diameter__min, gill-color__p,
stem-color__f SATURATED ; stem-root__f, stem-surface__f TENSION_SPLIT.
Sous family : 9 DIVERGENT (cap-color__r, cap-shape__c,
gill-attachment__f, gill-color__f, gill-spacing__f, habitat__h,
stem-height__min, stem-surface__t, veil-color__u), ring-type__m et
ring-type__nb_modalites SATURATED. Sur l'ensemble des 47 424
signatures : NULL_CONTRADICTED 44 074, DIVERGENT 2 008, SATURATED
1 056, TENSION_SPLIT 285, CRITICAL 1.

Ablation ordre 1 : class 5,6 %, family 2,8 % (total deux loupes nommé :
1 913/45 904 = 4,2 %). Transitions sous class (1 281 changements) :
NULL_CONTRADICTED → SATURATED 477, NULL_CONTRADICTED → DIVERGENT 209,
SATURATED → NULL_CONTRADICTED 187, DIVERGENT → NULL_CONTRADICTED 147,
TENSION_SPLIT → SATURATED 104, SATURATED → TENSION_SPLIT 104, autres
53. Sous family (632) : NULL_CONTRADICTED → DIVERGENT 285, DIVERGENT →
NULL_CONTRADICTED 226, SATURATED → NULL_CONTRADICTED 75,
NULL_CONTRADICTED → SATURATED 45, NULL_CONTRADICTED → CRITICAL 1. Les
bascules vont dans les deux sens sous les deux loupes.

Pivots flux (retrait qui change le plus de verdicts) : sous class,
gill-attachment__manquant 10,6 % (16/151), family 9,9 %,
Cap-surface__manquant et ring-type__manquant 9,3 %,
Spore-print-color__manquant, gill-attachment__a et ring-type__z 8,6 % ;
sous family, class 10,6 %, puis trois indicateurs `__manquant` à
8,6 %. Le motif de tête est la **structure des manquants**, pas un
trait biologique nommé : les indicateurs de manquant des traits à
manquants massifs (gill-attachment, Cap-surface, ring-type,
Spore-print-color, veil-color, stem-surface) sont les pivots
récurrents des deux loupes. Pivots agrégés par bloc-trait : class —
family 9,9 %, gill-attachment et Spore-print-color 6,5 %, stem-height
6,0 % ; family — class 10,6 %, gill-attachment 4,4 %, gill-spacing
4,1 %. Cibles les plus sensibles : class — gill-color__p 76,8 %,
stem-color__f 66,9 %, cap-diameter__min et stem-height__max 65,6 %,
stem-color__w 64,2 % ; family — cap-color__y 63,6 %, gill-color__o
57,0 %, ring-type__nb_modalites 37,1 %. La moitié des cibles ne bouge
sous aucune ablation : la contextualité moteur 1 vit sur une minorité
de cibles instables.

Ajout peu communs : ADD_ALL 11,8 % sous les deux loupes, contre
retrait 5,6 % / 2,8 % — l'asymétrie du 6 décembre et du bras 1 se
reproduit, avec un rapport ajout/retrait de ~2,1 (class) et ~4,2
(family). rarete_moyenne est l'ajout le plus fort sous les deux
loupes (18,4 % class, 11,2 % family).

## Moteur 2 champion — détail

Verdicts FULL par loupe : 135/152 LINEAR_OR_STOCHASTIC_NULL sous
chaque loupe ; class — 8 NONLINEAR_STRUCTURE, 7
DIM_ANOMALY_VS_SURROGATE, 2 INSUFFICIENT_VALID_SURROGATES ; family — 7,
8, 2. Sur les 7 600 signatures : LINEAR_OR_STOCHASTIC_NULL 6 803,
DIM_ANOMALY_VS_SURROGATE 461, NONLINEAR_STRUCTURE 236,
INSUFFICIENT_VALID_SURROGATES 100 (50 par loupe, les contextes des 2
cibles sans substitut valide).

Ablation par bloc-trait : class 14,2 %, family 16,3 % (total deux
loupes nommé : 928/6 080 = 15,3 %). Transitions sous class (432) :
NONLINEAR_STRUCTURE → nul 131, nul → DIM_ANOMALY 130, DIM_ANOMALY →
nul 108, nul → NONLINEAR_STRUCTURE 55, autres 8. Sous family (496) :
nul → DIM_ANOMALY 166, DIM_ANOMALY → nul 127, NONLINEAR_STRUCTURE →
nul 120, nul → NONLINEAR_STRUCTURE 74, autres 9. Contrairement au bras
1, où le taux décrivait trois cibles instables, ici 101/152 cibles
(class) et 109/152 (family) changent sous au moins une ablation de
bloc : l'instabilité est répartie, ce que le grain bloc explique en
partie (retirer un trait entier déplace plus de contexte que retirer
un flux).

Katz et pilotes : pilotes agents28 diffus — Danco 483 (class) / 479
(family), PCA_Participation 276/277, BoxCounting, PermutationEntropy,
PersistentHomology, Higuchi ; Katz 94/122, loin derrière. Rétention
IAAFT minimale 1,0 sur les signatures valides. Significatifs α = 0,03 :
class 102 agents28 → 121 katz27 (7 perdus, 26 gagnés), family 107 →
116 (16 perdus, 25 gagnés), sur 3 750 valides par loupe ; p moyen
0,481 → 0,469 (class), 0,486 → 0,476 (family). Les significatifs FULL
sont listés au verdict ; le reste vit dans les contextes
ablatés/ajoutés, ce qui, en descriptif, ne se lit pas comme une
structure des cibles.

## Concordance des moteurs

Class : 127 accords (127 doubles nuls, 0 double structure), 23
désaccords (8 non nul moteur 1 / nul champion, 15 nul moteur 1 / non
nul champion), 2 indéterminées. Family : 126 accords (125 doubles
nuls, 1 double structure : ring-type__m), 24 désaccords, 2
indéterminées. Le taux de 84–85 %, proche des 86,9 % du 6 décembre et
au-dessus des 66,7 % du bras 1, est porté par l'abondance des doubles
nuls (151 flux de contexte, n = 173) : sur les cibles où au moins un
moteur voit une structure, l'autre ne la confirme presque jamais.
Lecture descriptive seulement ; aucun des deux moteurs ne valide
l'autre.

## Comparaison directe bras 1 / bras 2 (lecture gelée)

- Ablation moteur 1 : 10,2 % (bras 1, 23 loupes) et 12,8 % (bras 1
  sous class) contre 5,6 % (class) et 2,8 % (family) — grain différent
  nommé (151 flux de contexte contre 21, flux binaires E1, n = 173
  contre 357), pas une baisse de structure démontrée.
- Ajout peu communs moteur 1 : 16,2 % → 11,8 % (les deux loupes) ;
  l'asymétrie ajout > retrait se reproduit et s'accentue en rapport.
- Champion : ablation 10,4 % par flux (bras 1) contre 14,2 % / 16,3 %
  par bloc (bras 2) — grains différents, non comparables directement ;
  ajout champion 14,8 % → 16,4 % / 15,1 %, comparable.
- FULL champion : 19/22 nuls et 0 significatif (bras 1) contre 135/152
  nuls par loupe et 9 / 4 significatifs katz27 au pas 1/34 (bras 2).
- Katz pilote : 2,3 % → 2,5 % / 3,2 % ; significatifs inchangés au
  bras 1, gain net katz27 au bras 2.
- Concordance : 66,7 % → 84,7 % / 84,0 %, portée par les doubles nuls
  (0 double structure sous class).
- Métriques R1 et season, absentes du bras 1 : cibles FULL distinctes
  (cap-diameter__min SATURATED, stem-height__max et stem-height__min
  DIVERGENT, season__s NONLINEAR_STRUCTURE significatif katz27,
  cap-diameter__max significatif FULL), season pivot bloc de tête sous
  family — visibles, pas dominants, les pivots de tête moteur 1 étant
  les indicateurs de manquants.

## Limites nommées

- Profils curatés d'espèces du guide Hardin 1999 via UCI 848 (Wagner,
  Heider & Hattab 2021, CC BY 4.0) : ensembles et ranges du guide, pas
  des spécimens mesurés ; couleurs en mots humains ; secondaire simulé
  (61 069 lignes) exclu, nommé ; classe p inclut comestibilité
  inconnue (fusion des auteurs).
- n = 173 espèces, descriptif seulement, aucun claim FWER (plancher
  calibré n ≥ 300) ; p champion au pas ~1/34, significatifs FULL tous
  à p = 0,0294, au bord de la grille.
- Contexte FULL de 151 flux pour 173 lignes : résidu ridge fortement
  contraint, asymétrie nommée contre le bras 1 (contexte 21, n = 357) ;
  les taux d'ablation moteur 1 et champion ne sont pas au même grain
  qu'au bras 1 (flux binaires E1, ablation champion par bloc).
- 9 traits à manquants massifs (veil-type 94,8 %, Spore-print-color
  89,6 %, veil-color 87,9 %, stem-root 84,4 %…) ; leurs indicateurs
  `__manquant` sont les pivots de tête moteur 1 — structure des
  manquants du guide, pas effet biologique démontré.
- Encodage E1/R1 gelé mais choix d'encodage ; contrôles réduits à class
  et family (adaptation gelée avant run, design complet infaisable) ;
  ordre des lignes = ordre du fichier, moteur 2 sensible à cet ordre ;
  nul par blocs moteur 1 non calibré.
- Paires sélectionnées top-5 pivots : taux gonflé par la sélection,
  nommé, non comparable aux paires neutres du 6 décembre.

## Suites proposées (décisions de Zackary)

1. Publication GitHub selon le décret « toujours tout publier » :
   nouveau dépôt dédié structuré (README FR/EN avec reproduction pas à
   pas, rapport, protocole, provenance, données, résultats agrégés et
   checkpoints individuels, figures, code, MANIFEST_SHA256.txt,
   archive zip complète en Release). Nom proposé :
   `universal-log-mushroom-173-tension` — rien publié avant son mot sur
   le nom.
2. Aucune suite de calcul lancée : les lectures ci-dessus sont
   descriptives ; toute relance (autre encodage, sensibilité à l'ordre
   des lignes, bras sur spécimens mesurés) demanderait un nouveau
   protocole gelé et son go.

## Fichiers

`PROTOCOLE.md`, `PROVENANCE.md`, `RAPPORT.md`,
`analyse_resultats.py/.json`, `build_rapport.py`, données hachées sous
`data/` (encodées + table d'encodage) et `data_raw/` (archive UCI 848
telle que téléchargée), résultats sous `results/` (3 CSV d'étapes +
checkpoints moteur 1, paires et champion), figures sous `figures/`,
moteurs copiés tels quels du bras 1 (aucun code moteur modifié),
runners `run_moteur1_rotations.py`, `run_paires_top5.py`,
`run_champion.py`, `preparer_donnees.py`, lanceur reprenable
`run_campaign.sh`, journal `campaign.log`, `MANIFEST_SHA256.txt`,
archive complète `champignons_173_especes_resultats.zip`.
