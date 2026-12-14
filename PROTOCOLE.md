# Protocole gelé — Bras 2 champignons : dataset primaire UCI 173 espèces

**Préparé et gelé le 8 décembre 2026, avant tout run de campagne.**
Go de Zackary : 7 déc. 2026 « Les deux, champion d'abord » (bras 1
terminé et livré le 7 déc. 18 h 52 EST), confirmé 8 déc. 2026
« Publie dans un nouveau dépôt dédié, puis lance les 173 espèces ».
Brouillon d'origine : `~/workspace/mushroom-tension/PROTOCOLE_173_ESPECES_BROUILLON.md`.
Provenance complète : `PROVENANCE.md` (écrite avant tout run).
Descriptif seulement : **aucun claim FWER** (n = 173 < plancher calibré
n ≥ 300 du 6 décembre), verdicts discrets, aucun score composite.

## Question

Les premiers flux quasi mesurés (3 métriques en ranges + season, à côté
des mots du guide) changent-ils la lecture par rapport au dataset 1987
(bras 1) ? Et où se situe ce système (173 espèces, 23 familles) dans la
mesure de contextualité du 6 décembre, comparé au bras 1
(ablation moteur 1 10,2 %, champion 10,4 %, ajout peu communs 16,2 %,
concordance moteurs 66,7 %) ?

## Données

`data/mushrooms_173_encoded.csv` (SHA-256 `7ecb60be…`, provenance et
chaîne complète dans `PROVENANCE.md`) : 173 espèces, une ligne par
espèce, profils curatés du guide Hardin 1999 via UCI 848
(Wagner, Heider & Hattab 2021, CC BY 4.0 sur le miroir UCI).
Secondaire simulé (61 069 lignes) EXCLU, nommé. `name` EXCLU
(identifiant unique). Classe 77 e / 96 p (p inclut comestibilité
inconnue, fusion des auteurs). Ordre des lignes = ordre du fichier,
arbitraire, nommé.

**Décisions gelées** (recommandations du brouillon, aucune valeur
inventée, aucune information jetée) :
- **R1** : chaque métrique → trois flux min, max, largeur (max−min).
  Valeur unique dans le fichier (= moyenne écrite, selon les
  métadonnées) : min = max = valeur écrite, largeur 0, nommé.
- **E1** : chaque trait nominal ensembliste → un flux binaire par
  modalité observée (présente 1, absente 0) + flux nombre de modalités
  + indicateur `__manquant` pour les 9 traits à manquants (sinon
  manquant et absent confondus). Modalités hors métadonnées
  (Cap-surface « d », stem-root « f ») gardées telles quelles.
- class p=0, e=1 ; family code par ordre d'apparition (23 valeurs),
  un seul flux catégoriel. Table : `data/mapping_encodage.json`.
- Résultat : **151 flux traits** (17 traits nominaux ensemblistes +
  3 métriques R1) + class + family = **153 flux**, + 3 flux peu communs
  dérivés (mêmes définitions que bras 1, adaptées ensembliste :
  fréquences de présence sur les 173 espèces, 17 traits nominaux,
  aucune information de class/family, fréquences sur tout
  l'échantillon, nommé descriptif).

## Design — miroir du bras 1, adaptation minimale nommée avant gel

L'encodage E1 multiplie les flux (153 contre 23 au bras 1). Le design
complet bras 1 (rotations contrôle×cible sur tous les flux, ablation
flux un-par-un) vaudrait 153×152 paires × 156 signatures =
**3 627 936 signatures moteur 1**, soit ≈ 141 h au coût mesuré
(0,14 s/signature, micro-bench 8 déc. 2026, n = 173, contexte 151).
Adaptation minimale, question inchangée, nommée ici avant tout run :
**les contrôles sont class ET family** (les deux loupes du bras,
jamais fusionnées) au lieu de chaque flux à tour de rôle ; les cibles
restent **tous les flux**. Conséquence nommée : les taux d'ablation
sont lus sous deux loupes nommées, pas moyennés sur 153 loupes comme
au bras 1 (23 loupes) ; la comparaison bras 1 se fait aussi sur le
sous-ensemble bras 1 sous contrôle class.

- **Moteur 1** (4 piliers, permutations par blocs ×100, PYTHONHASHSEED=0,
  graines crc32/hash comme bras 1) : contrôles class, family ×
  152 cibles chacun, contexte FULL = 151 autres flux ; ablation REMOVE
  chaque flux de contexte (151) ; ADD chaque peu commun et les trois
  ensemble (4). Par paire : 156 signatures.
  **Total gelé : 2 × 152 × 156 = 47 424 signatures.**
- **Paires ordre 2 sélectionnées** : top-5 pivots flux par cible sous
  chaque contrôle (changement de verdict d'abord, |z_null| en
  départage, comme bras 1), 10 paires par cible.
  **Total gelé : 2 × 152 × 10 = 3 040 paires.**
- **Moteur 2 champion** (29 agents, 33 IAAFT) : contrôles class ET
  family, 152 cibles chacun, contexte FULL ; ablation par
  **bloc-trait** (retirer d'un coup tous les flux d'un trait ; le bloc
  de la cible n'est jamais retiré ; 20 retraits par cible) — adaptation
  nommée : l'ablation flux champion vaudrait 47 424 analyze ≈ 18 h au
  coût mesuré (1,39 s/analyze) ; l'ablation par bloc donne les pivots
  au niveau trait, le moteur 1 gardant le grain flux. ADD peu communs
  (4). Par cible : 25 analyze. katz27 primaire, agents28 témoin,
  mêmes résultats, jamais fusionnés.
  **Total gelé : 2 × 152 × 25 = 7 600 analyze.**
- **Total campagne gelé : 58 064 évaluations.** Coût pur estimé sur
  mesures du 8 déc. : moteur 1 ≈ 1,8 h, paires ≈ 0,1 h, champion
  ≈ 2,9 h, soit ≈ 4,9 h hors redémarrages et reprises.
- Checkpoints par (contrôle, cible) dès le départ, lanceur reprenable
  `run_campaign.sh`, aucun run partiel compté. Moteurs copiés tels
  quels du bras 1, aucun code moteur modifié (SHA dans PROVENANCE.md).

## Lecture gelée avant résultats

Mêmes lectures que bras 1, par loupe (class, family séparément) :
taux de changement de verdict par ablation ordre 1 comparé aux
12 systèmes du 6 décembre et au bras 1 (global et sous class) ;
pivots par flux retiré (moteur 1) et par bloc-trait retiré (champion) ;
ajout peu communs contre retrait ; concordance moteur 1/moteur 2 par
cible sur les verdicts FULL ; part où Katz pilote le MaxT et
significatifs katz27 contre agents28 à α = 0,03 ; verdicts FULL par
contrôle. Plus la comparaison directe bras 1 / bras 2 : les flux
métriques R1 (min, max, largeur) et season sont-ils pivots, cibles
significatives ou verdicts distincts, là où les mots du guide ne
l'étaient pas ? Seuils lus en plateaux de rangs quand un pourcentage
est rapporté. Sensibilité à l'ordre des lignes nommée pour le moteur 2.

## Limites nommées

Profils curatés d'un guide, pas des spécimens mesurés ; ensembles et
ranges du guide, pas des mesures par individu ; mots humains pour les
couleurs ; n = 173 espèces, descriptif seulement, aucun claim FWER ;
contexte FULL de 151 flux pour n = 173 lignes — le résidu ridge est
fortement contraint, asymétrie nommée contre le bras 1 (contexte 21,
n = 357) ; 9 traits à manquants massifs (veil-type 94,8 %,
Spore-print-color 89,6 %, veil-color 87,9 %, stem-root 84,4 %) dont
les flux sont presque constants ; nul par blocs non calibré ;
encodage E1/R1 gelé mais choix d'encodage, sensibilité déjà prouvée
sur le dataset 1987 le 27 octobre ; contrôles réduits à class et
family (adaptation ci-dessus).

## Lancement (après publication du bras 1 vérifiée, par le parent)

```
systemd-run --unit=mush173-campaign --collect --working-directory=/home/hatch/workspace/mushroom-173 /bin/bash /home/hatch/workspace/mushroom-173/run_campaign.sh
```
Surveillance : checkpoints `results/moteur1/ctrl_*__cible_*.csv`
(304 paires), `results/paires/` (304), `results/champion/` (304) ;
fin = « CAMPAGNE TERMINÉE » dans `campaign.log` + 3 CSV d'étapes
(47 424 / 3 040 / 7 600 lignes attendues).
