# Champignons, bras 2 — 173 espèces passées dans l'instrument

## Version claire du rapport de campagne du 8 décembre 2026

Ce document dit exactement la même chose que `RAPPORT.md`, le rapport
original de la campagne. Aucun chiffre n'a été enlevé. Aucun résultat
n'a été changé. La différence : tout est expliqué pas à pas, en phrases
courtes, avec un glossaire avant les résultats et un exemple concret
pour chaque résultat.

Le rapport original reste intact. Les résultats restent intacts. Aucun
code moteur n'a été touché pour écrire cette version.

**Le verdict en une phrase :** la campagne est complète, les comptes
sont exacts (58 064 évaluations), et le fait le plus solide est le
même qu'aux campagnes précédentes — ajouter au contexte des
informations peu communes change la conclusion plus souvent que
retirer une information ordinaire. Le reste est descriptif : on
cartographie, on ne prédit rien.

---

## 1. Résumé en langage simple

### Qu'est-ce qu'on a fait ?

On a pris 173 espèces de champignons décrites dans un guide. Pour
chaque espèce, le guide dit des choses comme : la couleur du chapeau,
la forme du chapeau, la couleur des lamelles, la saison, la taille du
chapeau, si l'espèce est comestible ou vénéneuse, et à quelle famille
elle appartient.

On a transformé ces descriptions en 151 colonnes de chiffres. On
appelle chaque colonne un **flux**. Par exemple, « le chapeau peut être
jaune » devient un flux qui vaut 1 si oui, 0 si non. « Le diamètre du
chapeau va de 3 à 8 cm » devient trois flux : le minimum (3), le
maximum (8) et la largeur de l'intervalle (5).

Ensuite, on a fait fonctionner deux instruments d'analyse, qu'on
appelle **moteur 1** et **champion**. Les deux posent la même question
de base, de deux façons différentes :

> Quand on regarde un trait d'une espèce, en tenant compte de tous les
> autres traits qui l'entourent, est-ce qu'il reste une structure
> particulière ? Et si on retire une pièce du contexte, est-ce que la
> conclusion change ?

C'est cela, la « grammaire de tension contextuelle » : mesurer à quel
point la conclusion sur un trait dépend du contexte qui l'entoure.

### L'image à garder en tête

Imaginez une photo de groupe. Le **trait examiné** (la cible), c'est
une personne au centre. Le **contexte**, ce sont toutes les autres
personnes autour. La **loupe** (le contrôle), c'est le point de vue
de tri : on range les espèces soit par comestibilité (loupe
**class**), soit par famille (loupe **family**), et on regarde la
photo dans cet ordre-là.

L'**ablation**, c'est retirer une personne de la photo et regarder si
la conclusion sur la personne du centre change. Si elle change
souvent quand on retire telle personne précise, cette personne est un
**pivot** : la pièce dont le retrait change le plus souvent la
conclusion.

### Qu'est-ce qu'on a trouvé ?

Cinq faits, du plus solide au plus fragile :

1. **Ajouter compte plus que retirer.** Quand on ajoute au contexte
   trois informations « peu communes » (des résumés sur la rareté des
   traits de chaque espèce), la conclusion change dans 11,8 % des cas,
   sous les deux loupes. Quand on retire un flux ordinaire, elle
   change dans 5,6 % des cas (loupe class) et 2,8 % (loupe family).
   Ce motif — l'ajout pèse plus que le retrait — avait déjà été vu le
   6 décembre sur 12 autres systèmes et au bras 1 sur les champignons
   de 1987. C'est la troisième fois qu'il apparaît.
2. **La dépendance au contexte est concentrée, pas diffuse.** La
   moitié des traits examinés ne changent de conclusion sous aucun
   retrait (76 sur 152 sous class, 79 sur 152 sous family). Quelques
   traits très sensibles portent l'essentiel des changements : les 5
   plus sensibles portent 40,0 % des changements sous la loupe class.
3. **Les pivots les plus forts ne sont pas des traits biologiques.**
   Ce sont les indicateurs « information manquante dans le guide ».
   Autrement dit : ce qui pèse le plus dans le contexte, c'est la
   structure des trous du guide, pas une couleur ou une forme nommée.
4. **Les tailles mesurées et la saison sont visibles, pas
   dominantes.** C'était la question de départ de ce bras : les
   premiers traits quasi mesurés (diamètre du chapeau, hauteur et
   épaisseur du pied, saison) changent-ils la lecture ? Réponse :
   ils apparaissent, la saison est même le pivot de tête sous la
   loupe family côté champion (21,1 %), mais ils ne renversent pas la
   lecture du bras 1.
5. **Les deux moteurs s'accordent surtout sur le vide.** Ils donnent
   la même réponse dans 84,7 % (class) et 84,0 % (family) des cas,
   mais presque toujours parce que les deux disent « rien de
   particulier ». Quand l'un voit une structure, l'autre ne la
   confirme presque jamais sur le même trait.

### Ce que ce travail ne dit pas

- Il ne dit pas quelles espèces sont comestibles. Il ne prédit rien.
- Il ne parle pas de champignons réels mesurés en forêt. Il parle de
  profils écrits dans un guide : des ensembles de valeurs possibles
  et des intervalles de tailles, avec des mots humains pour les
  couleurs. Aucune mesure instrumentale.
- Avec 173 espèces, on est sous le plancher de calibration de
  l'instrument (300 lignes). Tout est donc **descriptif** : on décrit
  ce que l'instrument voit sur ce système, sans affirmation
  statistique confirmatoire.

---

## 2. Glossaire — tous les mots, avant les résultats

| Mot | Ce que ça veut dire, simplement | Exemple concret ici |
|---|---|---|
| **Flux** | Une colonne de chiffres : une information, pour les 173 espèces. | `cap-color__y` vaut 1 si le guide dit que le chapeau peut être jaune, 0 sinon. |
| **Cible** | Le flux qu'on examine. On demande : reste-t-il une structure dans ce flux, une fois le contexte pris en compte ? | Quand la cible est `gill-color__p` (lamelles roses possibles), on l'examine entourée des 151 autres flux. |
| **Contrôle / loupe** | Le point de vue de tri. On range les 173 espèces selon le contrôle, et l'instrument lit les flux dans cet ordre. Changer de loupe, c'est changer de point de vue, pas changer de données. | Loupe **class** : triées comestible / vénéneux-ou-inconnu. Loupe **family** : triées par famille (23 familles). |
| **Contexte FULL** | Tous les autres flux qui entourent la cible, au complet. « FULL » = contexte entier, rien retiré. | 151 flux de contexte autour de chaque cible. |
| **Ablation** | Retirer une pièce du contexte et regarder si la conclusion (le verdict) sur la cible change. | Retirer `habitat__w` du contexte de `gill-color__p` : le verdict change-t-il ? |
| **Taux d'ablation** | La proportion de retraits qui changent le verdict. C'est la mesure de dépendance au contexte. | 5,6 % sous class = 1 281 changements sur 22 952 retraits. |
| **Pivot** | La pièce dont le retrait change le plus souvent la conclusion. | `gill-attachment__manquant` : son retrait change 10,6 % des verdicts sous class, le plus de tous les flux. |
| **Flux peu communs** | Trois flux fabriqués par nous, qui résument la rareté des traits de chaque espèce. Ils ne sont pas dans le guide ; ils sont calculés à partir des fréquences des traits sur les 173 espèces. | `rarete_moyenne`, `nb_modalites_rares`, `entropie_rang` (détail plus bas). |
| **Ajout (ADD)** | L'inverse de l'ablation : on ajoute un flux peu commun au contexte et on regarde si le verdict change. **ADD_ALL** = ajouter les trois d'un coup. | ADD_ALL change 11,8 % des verdicts, sous les deux loupes. |
| **Paires (ordre 2)** | Retirer deux pivots à la fois au lieu d'un. | Pour chaque cible, les 5 pivots les plus forts donnent 10 paires possibles. |
| **Annulation** | Retirer deux pivots restaure le verdict de départ, alors qu'en retirer un seul le changeait. Les deux pièces se compensent. | 274 cas sous class, 18,0 % des paires. |
| **Synergie pure** | Retirer les deux ensemble change le verdict, alors qu'aucun des deux seul ne le changeait. | Seulement 23 cas sous class, 1,5 % des paires. Rare. |
| **Flip partagé** | Retirer l'un ou l'autre change le verdict de la même façon : l'effet est partagé entre les deux pièces. | 221 cas sous class, 14,5 % des paires. |
| **Invariant** | Retirer la paire ne change rien. | 1 002 cas sous class. |
| **Moteur 1** | Le premier instrument. Il enlève du flux cible la part que le contexte explique de façon simple (projection linéaire), puis mesure la forme de ce qui reste (le résidu), et compare à des versions mélangées des mêmes données. | 47 424 signatures calculées dans cette campagne. |
| **Champion (moteur 2)** | Le deuxième instrument. 29 estimateurs différents regardent le résidu, chacun avec sa propre façon de mesurer. On compare à 33 versions de substitution (substituts IAAFT) qui gardent les propriétés de base mais brisent la structure fine. | 7 600 analyses dans cette campagne. |
| **Verdict** | La conclusion discrète de l'instrument sur une cible dans un contexte donné. Un mot, pas un score. | `NULL_CONTRADICTED`, `DIVERGENT`, etc. (tableaux ci-dessous). |
| **Signature** | Le résultat complet d'une évaluation : les mesures, le verdict, et pour le champion la valeur p. | 58 064 signatures au total dans la campagne. |
| **katz27 / agents28** | Deux variantes du champion. **agents28** : les 28 estimateurs entrent dans le test global (MaxT), y compris celui qui s'appelle Katz. **katz27** : Katz est retiré du test global (27 estimateurs), mais reste parmi les 29 agents observés. katz27 est la variante principale (le « champion »), agents28 est le témoin. Jamais fusionnées. | Significatifs sous class : 102 en agents28, 121 en katz27. |
| **Katz pilote / MaxT** | Le MaxT est le test global du champion : il prend le maximum des 28 (ou 27) estimateurs. Le « pilote » est l'estimateur qui fournit ce maximum, donc qui décide du résultat. « Katz pilote » = c'est Katz qui décide. | Katz pilote dans 2,5 % des signatures sous class, 3,2 % sous family. |
| **Valeur p** | Pour le champion : la proportion de substituts qui font au moins aussi fort que les données réelles. Petit p = les données réelles se distinguent des substituts. | p = 0,0294 veut dire 1 sur 34. |
| **p = 0,0294 = 1/34, le plancher** | Il y a 33 substituts + les données réelles = 34 valeurs. Le plus petit p possible est donc 1/34 = 0,0294. On ne peut pas descendre plus bas : c'est le premier pas de la grille. Un résultat « significatif » ici est donc juste au bord de ce que la grille permet de dire. | Les 9 + 4 cibles significatives en FULL sont toutes exactement à p = 0,0294. |
| **Seuil α = 0,03** | La barre choisie avant la campagne : p ≤ 0,03 compte comme « significatif ». Avec la grille en 1/34, cela veut dire : seul le pas le plus bas (0,0294) passe la barre. | 0,0588 = 2/34 ne passe pas. |
| **Descriptif / claim FWER** | Un claim FWER serait une affirmation statistique confirmatoire du type « ce résultat tient, erreur contrôlée ». La calibration du 6 décembre a montré que l'instrument tient sa promesse à partir de 300 lignes. Ici n = 173 : on décrit, on ne revendique pas. | Tout ce rapport est descriptif. |
| **Concordance** | À quel point les deux moteurs donnent la même réponse (structure ou rien) sur la même cible. | 84,7 % sous class, 84,0 % sous family. |
| **Double nul** | Les deux moteurs disent « rien de particulier » sur la même cible. C'est un accord, mais un accord sur le vide. | 127 des 127 accords sous class sont des doubles nuls. |
| **Double structure** | Les deux moteurs voient une structure sur la même cible. C'est l'accord fort. | 0 sous class ; 1 sous family (`ring-type__m`). |
| **Encodage E1** | Pour un trait en mots avec plusieurs valeurs possibles : un flux binaire par valeur (présente = 1, absente = 0), plus un flux « nombre de valeurs », plus un indicateur « manquant » si le guide ne dit rien. Aucune information jetée. | `cap-color` (couleur du chapeau, 12 couleurs possibles) devient 13 flux : `cap-color__e`, `cap-color__o`, …, `cap-color__k`, plus `cap-color__nb_modalites`. |
| **Encodage R1** | Pour une taille donnée en intervalle : trois flux, le minimum, le maximum, et la largeur (max − min). Si le guide donne une seule valeur, c'est une moyenne écrite : min = max = cette valeur, largeur 0. Aucune valeur fabriquée. | `cap-diameter` devient `cap-diameter__min`, `cap-diameter__max`, `cap-diameter__largeur`. |
| **Indicateur `__manquant`** | Un flux qui vaut 1 quand le guide ne renseigne pas le trait pour cette espèce. Il sépare « absent » de « on ne sait pas ». | `veil-type__manquant` vaut 1 pour 164 espèces sur 173 (94,8 %). |
| **Bloc-trait** | Tous les flux d'un même trait, retirés d'un coup. C'est l'ablation du champion. | Retirer le bloc `stem-color` enlève 14 flux d'un coup. |
| **Checkpoint** | Un fichier de résultat par (loupe, cible). Si la machine redémarre, on reprend là où on était ; aucun travail partiel n'est compté. | 304 checkpoints par étape. |
| **Comptes gelés** | Les nombres d'évaluations écrits dans le protocole avant le lancement. À la fin, on vérifie qu'on a exactement ces nombres. | 47 424 + 3 040 + 7 600 = 58 064. Exact. |

### Les trois flux peu communs, en détail

Ils sont calculés à partir des fréquences des modalités des 17 traits
en mots, sur les 173 espèces. Ils ne contiennent aucune information de
comestibilité ni de famille. Les fréquences sont calculées sur tout
l'échantillon : c'est nommé, et c'est une limite descriptive.

- `rarete_moyenne` : en moyenne, à quel point les traits de cette
  espèce sont rares parmi les 173 espèces.
- `nb_modalites_rares` : combien de traits rares cette espèce porte.
- `entropie_rang` : une mesure de la dispersion des rangs de rareté
  de ses traits.

L'idée testée : ces résumés de rareté, ajoutés au contexte,
changent-ils la conclusion plus souvent qu'un flux ordinaire retiré ?
Réponse : oui, sous les deux loupes et les deux moteurs (section 5.3).

### Les verdicts du moteur 1, en langage simple

Le moteur 1 mesure quatre choses sur ce qui reste du flux cible une
fois le contexte pris en compte. Chaque mesure est comparée à 100
versions mélangées des mêmes données. Si une mesure dépasse le mélange
de plus de 2 écarts-types (z > 2), elle « parle ». Le verdict est le
mot qui résume quelles mesures parlent :

| Verdict | Ce qui parle | Lecture simple |
|---|---|---|
| `NULL_CONTRADICTED` | Rien ne parle (tous les z < 2 en valeur absolue). | « Rien de particulier » : le résidu ressemble aux versions mélangées. C'est le verdict nul du moteur 1. |
| `DIVERGENT` | La mesure de dimension (Levina–Bickel) parle seule. | Le résidu occupe l'espace autrement que le mélange : il « diverge ». |
| `SATURATED` | La mesure de rugosité (Higuchi) parle seule. | Le résidu est plus rugueux, plus saturé en détail que le mélange. |
| `TENSION_SPLIT` | Dimension et rugosité parlent toutes les deux. | Les deux lectures tirent en même temps : tension partagée. |
| `CRITICAL` | La mesure d'entropie de permutations parle (sans que la dimension parle). | Le résidu a un ordre interne particulier. Très rare ici : 1 seule fois sur 47 424 signatures. |

### Les verdicts du champion, en langage simple

Le champion compare le résidu à 33 substituts IAAFT : des versions
fabriquées qui gardent la distribution et les corrélations de base,
mais brisent la structure fine. Si le réel se distingue des
substituts, il y a quelque chose que le simple et le linéaire
n'expliquent pas.

| Verdict | Lecture simple |
|---|---|
| `LINEAR_OR_STOCHASTIC_NULL` | « Rien de particulier » : le résidu ressemble aux substituts. Ce qu'on voit s'explique par du linéaire ou du hasard. C'est le verdict nul du champion. |
| `NONLINEAR_STRUCTURE` | Le résidu a une structure que les substituts n'ont pas : quelque chose de non linéaire est là. |
| `DIM_ANOMALY_VS_SURROGATE` | La dimension du résidu est anormale par rapport aux substituts : il occupe l'espace autrement. |
| `INSUFFICIENT_VALID_SURROGATES` | L'instrument n'a pas pu fabriquer assez de substituts valides pour juger. Pas de verdict : indéterminé. Ici, 2 cibles par loupe, les mêmes sous les deux loupes : `does-bruise-or-bleed__nb_modalites` et `has-ring__nb_modalites`. |

Attention à ne pas confondre verdict et significativité : un verdict
non nul dit « la forme se distingue », la valeur p dit « le test
global passe la barre α = 0,03 ». Les deux ne coïncident pas toujours.
Exemple réel : `cap-diameter__max` sous class a un verdict nul
(`LINEAR_OR_STOCHASTIC_NULL`) mais un p significatif (0,0294) dans les
deux variantes.

---

## 3. Les données, pas à pas — d'où ça vient, ce que c'est, ce que ce n'est pas

### Provenance complète

- **Le guide d'origine** : « Mushrooms and Toadstools », Patrick
  Hardin, éditions Zondervan, 1999. C'est un guide de terrain papier.
  Chaque espèce y a une fiche : couleurs possibles, formes possibles,
  tailles, saison, habitat, comestibilité.
- **L'article qui a numérisé le guide** : Wagner, Heider & Hattab
  (2021), « Mushroom data creation, curation, and simulation to
  support classification tasks », *Scientific Reports* 11, 8134.
  DOI : 10.1038/s41598-021-87602-3.
- **Le dépôt** : UCI Machine Learning Repository, dataset n° 848,
  « Secondary Mushroom ». DOI du dataset : 10.24432/C5FP5Q. Page :
  https://archive.ics.uci.edu/dataset/848/secondary+mushroom+dataset
  (relue le 8 décembre 2026).
- **Licence du miroir UCI** : CC BY 4.0 (Creative Commons Attribution
  4.0 International), vérifiée dans la page UCI le 8 décembre 2026.
- **Téléchargement** : le 8 décembre 2026, depuis l'archive statique
  UCI. Les hachages SHA-256 de chaque fichier téléchargé sont dans
  `PROVENANCE.md`. Le fichier utilisé, `primary_data.csv`, a pour
  SHA-256
  `3b17b673a568cb0c9181f6c8dfcbaf73c5697da32a7a9a73ee635668f0992b6d`.

### La nature des lignes — le point le plus important

Une ligne = une espèce. 173 espèces, 23 familles. Mais ce ne sont
**pas des spécimens mesurés**. Ce sont des **profils curatés** :
quelqu'un a lu le guide et écrit, pour chaque trait, l'**ensemble des
valeurs possibles** de l'espèce. Exemple : si le guide dit que le
chapeau d'une espèce peut être convexe ou plat, le fichier contient
l'ensemble [x, f] pour `cap-shape`. Pour les tailles, le guide donne
un **intervalle** : par exemple un diamètre de chapeau « de 3 à 8
cm ». Les couleurs sont des **mots humains** du guide, pas des mesures
de couleur. Aucune chimie, aucune microscopie, aucun ADN, aucune
date, aucun lieu.

Deux conséquences à garder en tête pour toute la lecture :

1. On analyse la structure des fiches du guide, pas la biologie
   mesurée des champignons.
2. Quand le guide ne dit rien sur un trait, c'est un trou dans la
   fiche. Ces trous ont leur propre structure, et on verra qu'elle
   pèse lourd dans les résultats.

### Ce qui a été exclu, et pourquoi c'est nommé

- **Le fichier secondaire simulé** (61 069 lignes, 353 lignes
  fabriquées par espèce) : exclu. Ce sont des données simulées par les
  auteurs, avec des hypothèses simplificatrices nommées dans
  l'article. Jamais des spécimens. Son SHA-256 est consigné dans
  `PROVENANCE.md`.
- **Le nom de l'espèce** (`name`) : exclu. C'est un identifiant
  unique par ligne ; il ne doit jamais devenir un flux.
- **236 espèces extraites du guide, 63 exclues** par les auteurs :
  il en reste 173. Les raisons d'exclusion sont celles des auteurs.

### La classe et les familles

- **Class** : 77 espèces « e » (comestible certain) et 96 espèces
  « p ». Attention : « p » mélange vénéneux certain **et**
  comestibilité inconnue ou non recommandée. C'est une fusion faite
  par les auteurs du dataset, nommée ici parce qu'elle change la
  lecture de la loupe class : ce n'est pas « poison contre
  comestible », c'est « comestible certain contre tout le reste ».
- **Family** : 23 familles, très inégales. Tricholoma 43 espèces,
  Russula 27, Bolete 14, Ink Cap 13, Cortinarius 11, Amanita 8, Wax
  Gill 8, Stropharia 8, Entoloma 7, Bracket Fungi 7, Mushroom 5,
  Lepiota 3, Bolbitius 3, Paxillus 3, Chanterelle 3, Pluteus 2,
  Oyster Mushroom 2, et 6 familles à 1 seule espèce (Crepidotus,
  Hydnum, Ear-Pick, Saddle-Cup, Morel, Jelly Discs).

### Les trous du guide, trait par trait

9 traits sur 20 ont des manquants, parfois massifs :

| Trait | Espèces sans information | Part |
|---|---|---|
| veil-type (type de voile) | 164 / 173 | 94,8 % |
| Spore-print-color (couleur de la sporée) | 155 / 173 | 89,6 % |
| veil-color (couleur du voile) | 152 / 173 | 87,9 % |
| stem-root (racine du pied) | 146 / 173 | 84,4 % |
| stem-surface (surface du pied) | 108 / 173 | 62,4 % |
| gill-spacing (espacement des lamelles) | 71 / 173 | 41,0 % |
| Cap-surface (surface du chapeau) | 40 / 173 | 23,1 % |
| gill-attachment (attache des lamelles) | 28 / 173 | 16,2 % |
| ring-type (type d'anneau) | 7 / 173 | 4,0 % |

Tous les autres traits sont renseignés pour les 173 espèces. Deux
modalités observées dans le fichier ne sont pas dans la liste des
métadonnées : Cap-surface « d » (18 espèces) et stem-root « f »
(3 espèces). Elles ont été gardées telles quelles, nommées. Pour
veil-type, une seule modalité est observée (« u », 9 espèces) ; les
164 autres espèces n'ont rien.

### Comment 173 espèces × 20 traits deviennent 151 flux

Le fichier d'origine a 23 colonnes : family, name, class, 17 traits
en mots et 3 tailles. Après exclusion du nom, l'encodage gelé
transforme les 20 traits en 151 flux :

- **17 traits en mots, encodage E1** : un flux binaire par valeur
  possible, plus le nombre de valeurs, plus l'indicateur manquant si
  le trait a des trous. Exemple complet : `cap-color` a 12 couleurs
  observées, donc 13 flux. `stem-color` en a 14. `veil-type`, presque
  toujours manquant, n'en a que 3.
- **3 tailles, encodage R1** : `cap-diameter` (cm), `stem-height`
  (cm), `stem-width` (mm) donnent chacune min, max, largeur, donc
  9 flux. Dans le fichier : cap-diameter a 172 intervalles et
  1 valeur unique ; stem-height 170 et 3 ; stem-width 162 et 11.
  Aucun intervalle inversé.
- **Total** : 151 flux traits + class + family = 153 flux, plus les
  3 flux peu communs dérivés = 156 colonnes dans le fichier encodé
  `data/mushrooms_173_encoded.csv` (SHA-256
  `7ecb60be8f07ce9d27c8d3b0156b292d0f49117aa662b9e1c2c4683c9fd59024`).
  La table qui dit quel flux vient de quel trait est
  `data/mapping_encodage.json` (SHA-256
  `2a68916baa8c2e5eecbceb99d4d3fb823cc50fd008094f8e3a8359ac2d1b6060`).
  Le script qui a produit l'encodage est `preparer_donnees.py`
  (SHA-256
  `88567c5a3cb439c45b4d6611a8c75ffbcfcfb076ce735b749973dac461f32e10`).

Pourquoi éclater les traits en flux binaires plutôt que coder chaque
trait en un seul nombre ? Parce qu'un trait ensembliste (« le chapeau
peut être jaune ou brun ») ne tient pas dans un seul nombre sans
inventer un ordre entre les couleurs. L'encodage E1 ne jette aucune
information et n'invente aucun ordre. Le prix à payer, nommé dès le
protocole : le contexte devient très grand (151 flux pour 173
espèces), et retirer 1 flux sur 151 est un petit geste. On y revient
dans les limites.

---

## 4. La méthode, pas à pas

### Le protocole a été gelé avant le premier calcul

`PROTOCOLE.md` a été écrit et gelé le 8 décembre 2026, avant tout run
de campagne, après le go de Zackary : « Publie dans un nouveau dépôt
dédié, puis lance les 173 espèces » (7 décembre : « Les deux,
champion d'abord »). La question, les encodages, les comptes et la
façon de lire les résultats étaient écrits avant de voir le moindre
résultat. C'est ce qui empêche de choisir après coup la lecture qui
arrange.

La question gelée était double :

1. Les premiers traits quasi mesurés (les 3 tailles en intervalles et
   la saison, à côté des mots du guide) changent-ils la lecture par
   rapport au bras 1, le dataset de 1987 qui n'avait que des mots ?
2. Où se situe ce système (173 espèces, 23 familles) dans la mesure
   de contextualité, comparé au bras 1 (ablation moteur 1 10,2 %,
   champion 10,4 %, ajout peu communs 16,2 %, concordance 66,7 %) et
   aux 12 systèmes du 6 décembre ?

### Les deux loupes, et pourquoi on ne les fusionne jamais

Chaque mesure est faite deux fois : une fois avec les espèces triées
par comestibilité (loupe class), une fois triées par famille (loupe
family). Les deux lectures sont rapportées côte à côte, jamais
moyennées, jamais fusionnées. Raison : chaque loupe est un point de
vue différent sur le même système. Moyenner deux points de vue
détruirait exactement l'information qu'on cherche : est-ce que la
conclusion dépend du point de vue ?

Au bras 1, chaque flux servait de loupe à tour de rôle (23 loupes).
Ici, avec 153 flux, le design complet aurait demandé 3 627 936
signatures moteur 1, soit environ 141 heures au coût mesuré
(0,14 seconde par signature). L'adaptation minimale, nommée dans le
protocole avant le lancement : garder les deux loupes qui portent la
question (class et family), et garder **toutes** les cibles. La
conséquence est nommée aussi : les taux sont lus sous deux loupes,
pas moyennés sur 153.

Le contrôle n'est jamais parmi les flux analysés : quand class est la
loupe, class sert au tri et n'est pas une cible ; family reste dans
le contexte et peut être cible, et inversement. Cela donne 152
cibles par loupe.

### Les trois étapes et leurs comptes

| Étape | Ce qu'on fait concrètement | Compte gelé | Compte obtenu |
|---|---|---|---|
| **Moteur 1** | Pour chaque loupe (2) et chaque cible (152) : 1 signature en contexte FULL, puis on retire chaque flux de contexte un par un (151 retraits), puis on ajoute chaque flux peu commun et les trois ensemble (4 ajouts). Total par cible : 156 signatures. | 2 × 152 × 156 = **47 424** | **47 424** |
| **Paires** | Pour chaque loupe et chaque cible : on prend les 5 pivots les plus forts de cette cible et on retire chaque paire (10 paires). | 2 × 152 × 10 = **3 040** | **3 040** |
| **Champion** | Pour chaque loupe et chaque cible : 1 analyse FULL, puis on retire chaque bloc-trait d'un coup (20 retraits ; le bloc de la cible n'est jamais retiré), puis les 4 ajouts peu communs. Total par cible : 25 analyses. | 2 × 152 × 25 = **7 600** | **7 600** |
| **Total** | | **58 064** | **58 064** |

Détail des comptes obtenus : moteur 1 = 304 signatures FULL + 45 904
ablations + 1 216 ajouts. Champion = 304 FULL + 6 080 ablations par
bloc + 1 216 ajouts.

Pourquoi le champion retire des blocs entiers et pas des flux un par
un ? Parce qu'une analyse champion coûte 1,39 seconde mesurée :
l'ablation flux par flux aurait demandé environ 18 heures. Le bloc
donne les pivots au niveau du trait (« retirer toute la couleur du
pied »), et le moteur 1 garde le grain fin, flux par flux. Conséquence
nommée : les taux champion du bras 2 (par bloc) ne sont pas au même
grain que ceux du bras 1 (par flux).

### Comment lire un taux d'ablation

Un taux d'ablation de 5,6 % sous la loupe class veut dire : sur
22 952 retraits d'un flux (152 cibles × 151 retraits), 1 281 ont
changé le verdict de la cible. Lecture simple : dans ce système, sous
ce point de vue, la conclusion sur un trait dépend d'une pièce
précise du contexte environ 1 fois sur 18.

Trois précautions de lecture, valables partout dans ce rapport :

1. **Le grain compte.** Retirer 1 flux sur 151 (bras 2) est un geste
   plus petit que retirer 1 flux sur 21 (bras 1). Un taux plus bas
   peut venir du grain, pas d'une structure plus faible.
2. **Un taux moyen peut cacher une concentration.** Si la moitié des
   cibles ne bouge jamais et que 5 cibles portent 40 % des
   changements, la moyenne ne raconte pas l'histoire. On donne donc
   toujours la concentration avec le taux.
3. **Un changement de verdict n'est pas un effet biologique.** C'est
   la conclusion de l'instrument qui bascule quand le contexte
   change. Cela mesure la dépendance au contexte, rien d'autre.

### L'exécution

Campagne lancée le 8 décembre 2026 à 06 h 01 EST, terminée à
16 h 12 EST (« CAMPAGNE TERMINÉE » à 21 h 12 UTC dans
`campaign.log`, dont les heures sont en UTC). Lanceur reprenable
`run_campaign.sh`, checkpoints par (loupe, cible) : 304 fichiers par
étape, plus 2 agrégats moteur 1. La machine a redémarré plusieurs
fois pendant la campagne ; chaque reprise est repartie des
checkpoints, aucun run partiel compté, rien perdu. Les moteurs sont
copiés tels quels du bras 1, aucun code moteur modifié (hachages dans
`PROVENANCE.md`). Hachages des résultats : moteur 1
`e7711b98710e82d480dbd6cd8a08b880c9050a4bd62b5ca1805c779838a9f7d9`,
paires
`6d1c4b8c50b671911a187ac32c0b10cbddc8f7c828472855af4cc04d90f0aca6`,
champion
`6dafd83638ff48fc84ca83ee08d575d627239bc8fe670cf306627cdb3636a1d9`.

---

## 5. Les résultats, un par un

Chaque résultat suit le même ordre : la question posée, ce qu'on a
fait concrètement, le chiffre avec son numérateur et son
dénominateur, un exemple concret nommé, ce que ça veut dire, et ce
que ça ne veut pas dire.

### 5.1 La campagne est complète, les comptes sont exacts

**Question.** A-t-on fait exactement les évaluations promises dans le
protocole gelé, malgré les redémarrages de la machine ?

**Ce qu'on a fait.** Compté les signatures sur disque, étape par
étape, et comparé aux comptes gelés écrits avant le lancement.

**Le chiffre.** Moteur 1 : 47 424. Paires : 3 040. Champion : 7 600.
Total : **58 064 évaluations**, exactement les comptes gelés.
Checkpoints : 304 par étape, plus 2 agrégats moteur 1.

**Exemple concret.** La campagne a duré de 06 h 01 à 16 h 12 EST.
Entre les deux, la machine a redémarré plusieurs fois. À chaque
reprise, le lanceur a sauté les checkpoints déjà écrits et continué
au suivant. Aucun run partiel n'a été compté.

**Ce que ça veut dire.** Les taux qui suivent portent sur le design
complet prévu, pas sur un sous-ensemble de fortune.

**Ce que ça ne veut pas dire.** Que les résultats sont « vrais » au
sens confirmatoire. Complet et exact ne veut pas dire significatif :
n = 173 reste sous le plancher calibré de 300, tout est descriptif.

### 5.2 Retirer un flux change peu de verdicts — mais le grain a changé, et l'effet est concentré

**Question.** À quel point la conclusion du moteur 1 sur un trait
dépend-elle d'une pièce précise du contexte ?

**Ce qu'on a fait.** Pour chaque loupe et chaque cible, retiré chaque
flux de contexte un par un (151 retraits par cible) et compté combien
de retraits changent le verdict par rapport au contexte FULL.

**Le chiffre.** Loupe class : **5,6 %** (1 281 changements sur
22 952 retraits). Loupe family : **2,8 %** (632 sur 22 952). Les deux
loupes ensemble, nommées sans les fusionner : 1 913 sur 45 904, soit
4,2 %. Repères : bras 1, 10,2 % en moyenne sur 23 loupes et 12,8 %
sous la seule loupe class ; 12 systèmes du 6 décembre, 10,1 %.

**Exemple concret.** La cible la plus sensible sous class est
`gill-color__p` (lamelles roses possibles) : 76,8 % des retraits
changent son verdict. Suivent `stem-color__f` (66,9 %),
`cap-diameter__min` et `stem-height__max` (65,6 % chacune),
`stem-color__w` (64,2 %). Sous family, la plus sensible est
`cap-color__y` (63,6 %), puis `gill-color__o` (57,0 %) et
`ring-type__nb_modalites` (37,1 %). À l'autre extrême, 76 cibles sur
152 sous class et 79 sur 152 sous family ne changent sous **aucun**
retrait. Les 5 cibles les plus sensibles portent 512 des 1 281
changements sous class, soit **40,0 %**.

**Ce que ça veut dire.** La dépendance au contexte, côté moteur 1,
vit sur une minorité de cibles instables. La moitié des traits
examinés sont indifférents à chaque retrait pris un par un. Et le
taux moyen plus bas qu'au bras 1 s'explique d'abord par le grain :
ici on retire 1 flux sur 151, au bras 1 on retirait 1 flux sur 21, et
chaque trait est éclaté en flux binaires. Le geste est plus petit,
donc il bascule moins souvent la conclusion.

**Ce que ça ne veut pas dire.** Que ce système a « moins de
structure » que celui du bras 1. Les grains diffèrent (151 flux de
contexte contre 21, n = 173 contre 357) : la comparaison directe des
taux ne mesure pas une baisse de structure. C'est pour cela que le
rapport donne toujours la concentration avec le taux.

### 5.3 Ajouter les peu communs change plus de verdicts que retirer un flux ordinaire

**Question.** Les trois résumés de rareté, ajoutés au contexte,
pèsent-ils plus qu'un flux ordinaire retiré ? C'est le test de
l'asymétrie ajout/retrait, déjà vue le 6 décembre et au bras 1.

**Ce qu'on a fait.** Pour chaque loupe et chaque cible, ajouté chaque
flux peu commun seul, puis les trois ensemble (ADD_ALL), et compté
les verdicts changés par rapport au FULL.

**Le chiffre.** ADD_ALL change **11,8 %** des verdicts moteur 1 sous
chaque loupe (18 cibles sur 152 sous class, 18 sur 152 sous family),
contre 5,6 % et 2,8 % au retrait. Le rapport ajout/retrait vaut donc
environ 2,1 sous class et 4,2 sous family. Un par un, sous class :
`rarete_moyenne` 18,4 %, `entropie_rang` 9,9 %,
`nb_modalites_rares` 8,6 % ; tous les ajouts ensemble, 74 sur 608,
soit 12,2 %. Sous family : 11,2 %, 7,2 %, 6,6 % ; tous ajouts 56 sur
608, soit 9,2 %. Côté champion, ADD_ALL change 16,4 % des verdicts
sous class (25 sur 152) et 15,1 % sous family (23 sur 152), proche
des 14,8 % du bras 1. Repères moteur 1 : bras 1, ajout 16,2 % contre
retrait 10,2 % ; 6 décembre, ajout 13,8 % contre retrait 10,1 %.

**Exemple concret.** `rarete_moyenne` est l'ajout le plus fort sous
les deux loupes : ajouté seul au contexte, il change le verdict de
près d'1 cible sur 5 sous class (18,4 %). Aucun retrait d'un flux
ordinaire n'atteint ce niveau : le pivot de retrait le plus fort est
à 10,6 %.

**Ce que ça veut dire.** L'asymétrie ajout/retrait se reproduit une
troisième fois, plus forte encore en rapport : l'information peu
commune, quand elle entre dans le contexte, déplace la conclusion
plus souvent qu'une pièce ordinaire quand elle en sort. Cela tient
sous les deux loupes et les deux moteurs.

**Ce que ça ne veut pas dire.** Que les flux peu communs sont des
traits biologiques. Ce sont des résumés calculés par nous, avec des
fréquences calculées sur tout l'échantillon. Le résultat dit quelque
chose sur la façon dont l'instrument réagit au contexte, pas sur les
champignons eux-mêmes.

![Retrait contre ajout, par loupe](figures/fig1_retrait_ajout_par_loupe.png)

Figure 1 — Pour chaque loupe et chaque moteur : la part de verdicts
changés quand on retire (bleu, moteur 1 ; orange, champion par bloc)
contre quand on ajoute les trois peu communs (ADD_ALL). Les lignes
pointillées sont les repères du bras 1. Partout, l'ajout dépasse le
retrait moteur 1.

### 5.4 Côté champion, retirer un trait entier change 14,2 % et 16,3 % des verdicts

**Question.** Quand on retire tout un trait d'un coup — par exemple
toute la couleur du pied — à quelle fréquence la conclusion du
champion bascule-t-elle ?

**Ce qu'on a fait.** Pour chaque loupe et chaque cible, retiré chaque
bloc-trait du contexte (20 retraits par cible, le bloc de la cible
jamais retiré), compté les verdicts changés.

**Le chiffre.** Loupe class : **14,2 %** (432 sur 3 040). Loupe
family : **16,3 %** (496 sur 3 040). Les deux loupes nommées
ensemble : 928 sur 6 080, soit 15,3 %. Repère bras 1 : 10,4 %, mais
au grain flux, pas au grain bloc.

**Exemple concret.** Les pivots bloc les plus forts : sous class,
`stem-surface` 19,0 %, `cap-color` 18,7 %, `Cap-surface` 17,3 % ;
sous family, `season` 21,1 %, `veil-color` 20,1 %, `ring-type`
19,0 %. Aucun pivot ne domine : entre le premier et le huitième, il
n'y a qu'environ 4 points d'écart. Et contrairement au bras 1, où le
taux décrivait trois cibles instables, ici 101 cibles sur 152 sous
class et 109 sur 152 sous family changent sous au moins un retrait de
bloc : l'instabilité est répartie.

**Ce que ça veut dire.** Deux choses. D'abord, retirer un trait
entier déplace plus de contexte que retirer un flux : le taux plus
élevé qu'au bras 1 est en partie un effet de grain, nommé. Ensuite,
un fait interne au bras 2 : la loupe family est la plus contextuelle
côté champion (16,3 % contre 14,2 %) et la moins contextuelle côté
moteur 1 (2,8 % contre 5,6 %). Les deux moteurs ne classent pas les
loupes dans le même ordre. Chaque moteur a sa propre loupe sur les
loupes.

**Ce que ça ne veut pas dire.** Que family est « la bonne loupe » ou
que le champion a raison contre le moteur 1. Aucun des deux moteurs
ne valide l'autre ; ils mesurent des formes différentes du même
résidu.

![Pivots bloc champion](figures/fig2_pivots_bloc_champion.png)

Figure 2 — Les 10 blocs-traits dont le retrait change le plus de
verdicts champion sous la loupe class (bleu), lus aussi sous la loupe
family (orange). Aucun bloc ne domine ; l'ordre change selon la
loupe.

### 5.5 En contexte complet, le champion dit « rien » 135 fois sur 152 — et 9 + 4 cibles passent la barre

**Question.** Sans rien retirer ni ajouter, que voit le champion sur
chaque cible, et combien de cibles passent la barre de significativité
α = 0,03 ?

**Ce qu'on a fait.** Une analyse champion par loupe et par cible, en
contexte FULL, dans les deux variantes katz27 (principale) et
agents28 (témoin).

**Le chiffre.** Par loupe : **135 cibles sur 152** en
`LINEAR_OR_STOCHASTIC_NULL` (« rien de particulier »), 15 verdicts non
nuls déterminables, 2 indéterminées. Sous class : 8
`NONLINEAR_STRUCTURE` et 7 `DIM_ANOMALY_VS_SURROGATE`. Sous family :
7 et 8. Les 2 indéterminées
(`INSUFFICIENT_VALID_SURROGATES`) sont les mêmes sous les deux
loupes : `does-bruise-or-bleed__nb_modalites` et
`has-ring__nb_modalites`.

Significatifs en FULL, variante principale katz27 : **9 cibles sous
class** — `Cap-surface__d`, `stem-root__r`, `stem-color__o`,
`veil-type__manquant`, `ring-type__g`, `ring-type__e`,
`Spore-print-color__n`, `season__s`, `cap-diameter__max` — et
**4 cibles sous family** — `gill-attachment__a`, `stem-root__r`,
`ring-type__g`, `ring-type__f`. En variante témoin agents28 : 8 sous
class, 2 sous family. Au bras 1, il y en avait 0. Tous ces p valent
exactement 0,0294 = 1/34.

**Exemple concret.** `season__s` (espèce présente en été) sous class :
verdict `NONLINEAR_STRUCTURE`, p = 0,0294 en katz27, donc
significatif ; p = 0,0588 en agents28, donc pas significatif. Le même
trait, la même loupe, deux variantes, deux réponses sur la barre.
Et `cap-diameter__max` : verdict nul, mais p = 0,0294 dans les deux
variantes. Verdict et significativité ne racontent pas la même chose.

**Ce que ça veut dire.** Le champion dit plus en FULL qu'au bras 1
(9 + 4 significatifs contre 0), sans que cela devienne une
affirmation : chaque p est au premier pas de la grille, le plus bas
possible, juste sous la barre. Avec 33 substituts, on ne peut pas
distinguer « juste significatif » de « très significatif ».

**Ce que ça ne veut pas dire.** Que ces 13 cibles sont des
découvertes. À n = 173, sous le plancher calibré, ce sont des
descriptions : là où l'instrument, sur ce système, se distingue de
ses substituts au premier pas de sa grille.

### 5.6 Les tailles et la saison : visibles, pas dominantes

**Question.** C'était la question gelée du bras : les premiers traits
quasi mesurés — diamètre du chapeau, hauteur du pied, épaisseur du
pied, saison — se comportent-ils autrement que les mots du guide ?

**Ce qu'on a fait.** Regardé ces flux comme cibles en FULL (verdicts
et significativité, deux moteurs, deux loupes) et comme pivots
(leur retrait change-t-il souvent la conclusion des autres ?).

**Le chiffre.** Côté moteur 1, cibles FULL sous class :
`cap-diameter__min` est `SATURATED`, `stem-height__max` est
`DIVERGENT`, et les 12 autres flux de taille et de saison sont
`NULL_CONTRADICTED`. Sous family : `stem-height__min` est
`DIVERGENT`. Côté champion sous class : `cap-diameter__max`
significatif en FULL (p = 0,0294, les deux variantes) et `season__s`
`NONLINEAR_STRUCTURE` significatif en katz27 seulement. Comme pivots
flux moteur 1 sous class, les tailles et la saison se classent entre
le rang 20 et le rang 124 sur 153 : `stem-height__max` 7,3 % (rang
20), `cap-diameter__max` et `season__s` 6,6 %. Aucun dans le top 8.
Le top 8 est dominé par les indicateurs `__manquant` :
`gill-attachment__manquant` 10,6 %, `family` 9,9 %,
`Cap-surface__manquant` et `ring-type__manquant` 9,3 %. Comme pivots
bloc champion : `season` est premier sous family (21,1 %) et à
15,0 % sous class ; `cap-diameter`, `stem-height` et `stem-width`
sont entre 12,8 % et 16,1 %, sous les pivots de tête.

**Exemple concret.** `season` est le plus fort des quatre : pivot de
tête sous family côté champion, cible significative sous class. Les
trois tailles apparaissent comme cibles distinctes
(`cap-diameter__min` SATURATED, `stem-height__max` et
`stem-height__min` DIVERGENT, `cap-diameter__max` significatif), mais
aucune ne domine les pivots.

**Ce que ça veut dire.** Réponse à la question gelée : non, les
intervalles de tailles et la saison ne renversent pas la lecture du
bras 1. Ils apparaissent comme cibles distinctes et, pour la saison,
comme pivot de premier plan sous la loupe family. Visibles, pas
dominants.

**Ce que ça ne veut pas dire.** Que les tailles ne comptent pas en
biologie. Elles sont ici des intervalles écrits dans un guide, pas
des mesures sur des spécimens. Et les pivots de tête du moteur 1
étant les indicateurs de manquants, c'est la structure des trous du
guide qui parle le plus fort, devant les traits nommés.

### 5.7 Katz pilote rarement, et son exclusion crée plus de significatifs qu'elle n'en retire

**Question.** Dans le test global du champion, à quelle fréquence
l'estimateur Katz est-il celui qui décide ? Et retirer Katz du test
global (katz27 contre agents28) change-t-il les significatifs ?

**Ce qu'on a fait.** Pour chaque signature champion valide, noté quel
estimateur fournit le maximum du MaxT (le pilote), et comparé les
significatifs à α = 0,03 entre les deux variantes. Sur 3 800
signatures par loupe, 3 750 ont une valeur p valide ; 50 sans p sont
nommées (les contextes des 2 cibles sans substitut valide).

**Le chiffre.** Katz pilote dans 94 signatures sur 3 800 sous class,
soit **2,5 %**, et 122 sur 3 800 sous family, soit **3,2 %**. Repères
: 11,7 % le 6 décembre, 2,3 % au bras 1. Les pilotes habituels sont
ailleurs : Danco pilote 483 fois sous class et 479 sous family,
PCA_Participation 276 et 277, puis BoxCounting, PermutationEntropy,
PersistentHomology, Higuchi. Katz, à 94 et 122, est loin derrière.

Significatifs : sous class, 102 en agents28 deviennent **121 en
katz27** (7 perdus, 26 gagnés). Sous family, 107 deviennent **116**
(16 perdus, 25 gagnés). Le p moyen baisse légèrement en katz27 :
0,481 → 0,469 sous class, 0,486 → 0,476 sous family. La rétention
IAAFT minimale est de 1,0 sur les signatures valides : aucun substitut
n'a été rejeté pour mauvaise qualité.

**Exemple concret.** Au bras 1, exclure Katz ne changeait aucun
significatif : 18 = 18. Ici, l'exclusion déplace les significatifs
dans les deux sens, avec un gain net de +19 sous class et +9 sous
family. Le cas `season__s` de la section 5.5 est un de ces gagnés :
significatif en katz27, pas en agents28.

**Ce que ça veut dire.** Sur ce système, les deux variantes ne sont
pas interchangeables. Katz pilote rarement, comme au bras 1, mais son
exclusion du test global déplace quand même les résultats, ici en
créant plus de significatifs qu'elle n'en retire.

**Ce que ça ne veut pas dire.** Ni inflation ni puissance. À
n = 173, sous le plancher calibré, ce gain net ne se lit pas comme
une preuve que katz27 « voit mieux ». Il dit seulement que le choix
de variante compte sur ce système, ce qui justifie de toujours
rapporter les deux, jamais fusionnées.

![katz27 contre agents28](figures/fig3_katz27_vs_agents28.png)

Figure 3 — Chaque point est une signature champion valide (7 500 au
total, deux loupes). Horizontal : p en variante témoin agents28.
Vertical : p en variante principale katz27. Les points rouges sont
ceux où Katz pilote le test agents28. Les lignes grises sont la barre
α = 0,03. La plupart des points sont sur la diagonale : les deux
variantes disent la même chose. Les écarts se voient surtout près de
la barre, là où un petit déplacement change le « significatif ».

### 5.8 Les deux moteurs s'accordent à 84–85 %, presque uniquement sur le vide

**Question.** Sur la même cible, en contexte FULL, les deux moteurs
disent-ils la même chose : structure, ou rien ?

**Ce qu'on a fait.** Pour chaque loupe et chaque cible, comparé le
verdict FULL du moteur 1 et celui du champion, réduits à « structure »
(verdict non nul) contre « rien » (verdict nul). Les 2 cibles
indéterminées du champion sont comptées à part.

**Le chiffre.** Loupe class : **84,7 % d'accord** (127 accords,
23 désaccords, 2 indéterminées). Loupe family : **84,0 %** (126
accords, 24 désaccords, 2 indéterminées). Repères : 66,7 % au bras 1,
86,9 % le 6 décembre. Mais les accords sont 127 doubles nuls et
**0 double structure** sous class ; 125 doubles nuls et 1 double
structure sous family (`ring-type__m`). Les désaccords vont dans les
deux sens : sous class, 8 cibles non nulles côté moteur 1 sont nulles
côté champion, et 15 cibles nulles côté moteur 1 sont non nulles côté
champion.

**Exemple concret.** `ring-type__m` sous family est la seule cible,
sur 304 lectures (2 loupes × 152 cibles), où les deux moteurs voient
une structure en même temps : SATURATED côté moteur 1, non nul côté
champion. Partout ailleurs, quand l'un voit quelque chose, l'autre
absorbe.

**Ce que ça veut dire.** Le taux d'accord élevé est porté par
l'abondance des doubles nuls : avec 151 flux de contexte pour 173
espèces, la plupart des cibles ne montrent rien aux deux moteurs. Sur
les cibles où au moins un moteur voit une structure, l'autre ne la
confirme presque jamais. Il n'y a pas d'inversion systématique comme
sur l'Ising quantique le 6 décembre : les désaccords vont dans les
deux sens.

**Ce que ça ne veut pas dire.** Que les moteurs se valident l'un
l'autre. Un accord sur le vide n'est pas une confirmation. Chaque
moteur voit une structure que l'autre absorbe ; c'est une information
sur les instruments autant que sur le système.

### 5.9 Retirer deux pivots à la fois : l'annulation domine, la synergie est rare

**Question.** Quand on retire deux pivots ensemble, que se passe-t-il
par rapport aux retraits un par un ? Les effets s'additionnent-ils,
se compensent-ils ?

**Ce qu'on a fait.** Pour chaque loupe et chaque cible, pris ses 5
pivots les plus forts (ceux dont le retrait seul change le plus le
verdict, départage par la force du signal), formé les 10 paires, et
retiré chaque paire. Puis classé chaque paire : invariant,
annulation, flip partagé, synergie pure (définitions au glossaire).

**Le chiffre.** Le verdict change dans **16,1 %** des paires sous
class (244 sur 1 520) et **16,8 %** sous family (255 sur 1 520) ;
499 sur 3 040 au total, soit 16,4 %. Détail des interactions, sous
class : invariant 1 002, annulation 274 (18,0 %), flip partagé 221
(14,5 %), synergie pure 23 (1,5 %). Sous family : invariant 1 036,
annulation 229, flip partagé 233, synergie pure 22. Total deux
loupes : invariant 2 038, annulation 503, flip partagé 454, synergie
pure 45. Repères : bras 1, changement 22,7 %, annulation 21,8 %,
synergie 3,2 % ; paires neutres du 6 décembre, 15,2 %.

**Exemple concret.** L'annulation, le cas le plus fréquent après
l'invariant : retirer le pivot A seul change le verdict, mais retirer
A et B ensemble le restaure. Le contexte compense : la deuxième pièce
retirée remet la conclusion à sa place. La synergie pure, le cas
inverse, n'arrive que 23 fois sous class.

**Ce que ça veut dire.** Même profil qu'au bras 1 : retirer deux
pivots restaure souvent le verdict de départ. Le contexte compense
plus qu'il ne révèle. La dose-réponse de la contextualité — ordre 1,
puis paires — se reproduit sur ce système.

**Ce que ça ne veut pas dire.** Que 16,1 % est comparable aux 15,2 %
du 6 décembre. Ici les paires sont choisies parmi les pivots les plus
forts de chaque cible : le taux est gonflé par cette sélection,
nommée dès le protocole. Les paires du 6 décembre étaient neutres.

---

## 6. Le détail complet, pour ne rien perdre

Cette section reprend, en langage clair, tous les détails chiffrés du
rapport original qui n'ont pas encore été donnés.

### 6.1 Moteur 1 : tous les verdicts

En contexte FULL, 152 cibles par loupe :

| Loupe | NULL_CONTRADICTED | DIVERGENT | SATURATED | TENSION_SPLIT |
|---|---|---|---|---|
| class | 144 (94,7 %) | 3 | 3 | 2 |
| family | 141 (92,8 %) | 9 | 2 | 0 |

Les cibles non nulles en FULL, nommées. Sous class : DIVERGENT —
`cap-color__y`, `cap-shape__x`, `stem-height__max` ; SATURATED —
`cap-diameter__min`, `gill-color__p`, `stem-color__f` ;
TENSION_SPLIT — `stem-root__f`, `stem-surface__f`. Sous family :
DIVERGENT — `cap-color__r`, `cap-shape__c`, `gill-attachment__f`,
`gill-color__f`, `gill-spacing__f`, `habitat__h`, `stem-height__min`,
`stem-surface__t`, `veil-color__u` ; SATURATED — `ring-type__m`,
`ring-type__nb_modalites`.

Sur l'ensemble des 47 424 signatures moteur 1 (FULL + ablations +
ajouts, deux loupes) : `NULL_CONTRADICTED` 44 074, `DIVERGENT`
2 008, `SATURATED` 1 056, `TENSION_SPLIT` 285, `CRITICAL` 1. Le
verdict nul domine partout ; les verdicts non nuls vivent surtout
dans les contextes modifiés.

### 6.2 Moteur 1 : dans quel sens les verdicts basculent

Quand un retrait change le verdict, de quoi vers quoi ?

Sous class, 1 281 changements : `NULL_CONTRADICTED` → `SATURATED`
477 ; `NULL_CONTRADICTED` → `DIVERGENT` 209 ; `SATURATED` →
`NULL_CONTRADICTED` 187 ; `DIVERGENT` → `NULL_CONTRADICTED` 147 ;
`TENSION_SPLIT` → `SATURATED` 104 ; `SATURATED` → `TENSION_SPLIT`
104 ; autres 53.

Sous family, 632 changements : `NULL_CONTRADICTED` → `DIVERGENT` 285 ;
`DIVERGENT` → `NULL_CONTRADICTED` 226 ; `SATURATED` →
`NULL_CONTRADICTED` 75 ; `NULL_CONTRADICTED` → `SATURATED` 45 ;
`NULL_CONTRADICTED` → `CRITICAL` 1. C'est ce dernier cas qui est
l'unique `CRITICAL` de toute la campagne.

Lecture simple : les bascules vont dans les deux sens sous les deux
loupes. Retirer une pièce fait apparaître une structure presque aussi
souvent qu'elle en fait disparaître. Il n'y a pas de sens privilégié.

### 6.3 Moteur 1 : les pivots, flux par flux

Le pivot est le flux dont le retrait change le plus de verdicts
(dénominateur : 151 cibles possibles par loupe, puisque le flux retiré
ne peut pas être sa propre cible).

Sous class : `gill-attachment__manquant` 10,6 % (16 sur 151),
`family` 9,9 %, `Cap-surface__manquant` et `ring-type__manquant`
9,3 %, `Spore-print-color__manquant`, `gill-attachment__a` et
`ring-type__z` 8,6 %.

Sous family : `class` 10,6 %, puis trois indicateurs `__manquant` à
8,6 %.

Le motif de tête est la **structure des manquants**, pas un trait
biologique nommé : les indicateurs de manquant des traits à trous
massifs (gill-attachment, Cap-surface, ring-type, Spore-print-color,
veil-color, stem-surface) sont les pivots récurrents des deux loupes.
Autrement dit, savoir **pour quelles espèces le guide ne dit rien**
pèse plus, dans le contexte, que la plupart des informations écrites.

Pivots regroupés par bloc-trait (moyenne des flux du bloc) : sous
class — `family` 9,9 %, `gill-attachment` et `Spore-print-color`
6,5 %, `stem-height` 6,0 % ; sous family — `class` 10,6 %,
`gill-attachment` 4,4 %, `gill-spacing` 4,1 %. Fait à noter : sous
chaque loupe, l'autre loupe est un pivot de tête. Le tri par
comestibilité pèse dans la lecture par famille, et inversement.

### 6.4 Champion : tous les verdicts

En contexte FULL, 152 cibles par loupe : 135
`LINEAR_OR_STOCHASTIC_NULL` sous chaque loupe ; sous class, 8
`NONLINEAR_STRUCTURE`, 7 `DIM_ANOMALY_VS_SURROGATE`, 2
`INSUFFICIENT_VALID_SURROGATES` ; sous family, 7, 8 et 2.

Sur l'ensemble des 7 600 signatures champion :
`LINEAR_OR_STOCHASTIC_NULL` 6 803, `DIM_ANOMALY_VS_SURROGATE` 461,
`NONLINEAR_STRUCTURE` 236, `INSUFFICIENT_VALID_SURROGATES` 100
(50 par loupe : tous les contextes des 2 cibles sans substitut
valide, FULL, ablations et ajouts confondus).

### 6.5 Champion : dans quel sens les verdicts basculent

Sous class, 432 changements par retrait de bloc :
`NONLINEAR_STRUCTURE` → nul 131 ; nul → `DIM_ANOMALY_VS_SURROGATE`
130 ; `DIM_ANOMALY_VS_SURROGATE` → nul 108 ; nul →
`NONLINEAR_STRUCTURE` 55 ; autres 8.

Sous family, 496 changements : nul → `DIM_ANOMALY_VS_SURROGATE` 166 ;
`DIM_ANOMALY_VS_SURROGATE` → nul 127 ; `NONLINEAR_STRUCTURE` → nul
120 ; nul → `NONLINEAR_STRUCTURE` 74 ; autres 9.

Lecture simple : comme côté moteur 1, les bascules vont dans les deux
sens. Retirer un trait fait apparaître une anomalie de dimension
presque aussi souvent qu'elle en fait disparaître une.

### 6.6 Champion : où vivent les significatifs

Les significatifs en FULL sont listés à la section 5.5 (9 sous class,
4 sous family en katz27). Le reste des 121 et 116 significatifs
katz27 vit dans les contextes modifiés (ablations et ajouts). En
lecture descriptive, cela ne se lit pas comme une structure des
cibles : cela dit que, dans certains contextes amputés ou augmentés,
le test global passe la barre. C'est une information sur la
sensibilité au contexte, pas une liste de découvertes.

---

## 7. Les deux loupes, côte à côte

| Mesure | Loupe class (tri par comestibilité) | Loupe family (tri par famille) |
|---|---|---|
| Ablation moteur 1 (retrait d'un flux) | 5,6 % (1 281 / 22 952) | 2,8 % (632 / 22 952) |
| Cibles inertes moteur 1 (aucun retrait ne change rien) | 76 / 152 | 79 / 152 |
| Ajout ADD_ALL moteur 1 | 11,8 % (18 / 152) | 11,8 % (18 / 152) |
| Ablation champion (retrait d'un bloc-trait) | 14,2 % (432 / 3 040) | 16,3 % (496 / 3 040) |
| Ajout ADD_ALL champion | 16,4 % (25 / 152) | 15,1 % (23 / 152) |
| Verdicts FULL moteur 1 non nuls | 8 / 152 | 11 / 152 |
| Verdicts FULL champion nuls | 135 / 152 | 135 / 152 |
| Significatifs FULL katz27 | 9 | 4 |
| Significatifs FULL agents28 | 8 | 2 |
| Katz pilote le MaxT | 2,5 % (94 / 3 800) | 3,2 % (122 / 3 800) |
| Significatifs agents28 → katz27 (toutes signatures valides) | 102 → 121 | 107 → 116 |
| Concordance des moteurs | 84,7 % | 84,0 % |
| Doubles structures | 0 | 1 (`ring-type__m`) |
| Paires : verdict changé | 16,1 % (244 / 1 520) | 16,8 % (255 / 1 520) |
| Pivot bloc champion de tête | `stem-surface` 19,0 % | `season` 21,1 % |
| Pivot flux moteur 1 de tête | `gill-attachment__manquant` 10,6 % | `class` 10,6 % |

Lecture simple du tableau : les deux loupes ne racontent pas la même
histoire. Sous class, le moteur 1 est plus sensible au contexte et le
champion trouve plus de significatifs. Sous family, c'est le champion
qui est le plus sensible au contexte, et la saison y devient le pivot
de tête. C'est exactement pour cela qu'on ne fusionne jamais les
loupes : la moyenne des deux colonnes ne décrirait aucun point de vue
réel.

---

## 8. Comparaison avec le bras 1 et le 6 décembre

Rappel des terrains. **6 décembre 2026** : campagne grammaire de
tension sur 12 systèmes (Ising classique et quantique, données cancer
WDBC, GBSG et ses strates, NCI-60), 17 144 évaluations moteur 1 et
780 signatures champion. **Bras 1 champignons** (7 décembre) : dataset
UCI de 1987, 8 124 descriptions d'échantillons hypothétiques du guide
Audubon 1981, échantillon stratifié de 357 lignes, 23 flux, 23 loupes
à tour de rôle, champion sous la seule loupe class. **Bras 2** (ce
rapport) : 173 espèces, 151 flux traits, 2 loupes.

| Mesure | 6 décembre (12 systèmes) | Bras 1 (champignons 1987) | Bras 2 (173 espèces) | Pourquoi ce n'est pas directement comparable |
|---|---|---|---|---|
| Ablation moteur 1 | 10,1 % | 10,2 % (23 loupes) ; 12,8 % sous class | 5,6 % class ; 2,8 % family | Grain différent : contexte de 151 flux contre 21 au bras 1 ; flux binaires éclatés ; n = 173 contre 357. Retirer 1 sur 151 est un geste plus petit que retirer 1 sur 21. |
| Ajout peu communs moteur 1 | 13,8 % | 16,2 % | 11,8 % sous les deux loupes | Comparable dans le motif : partout, l'ajout dépasse le retrait. Le niveau exact dépend du grain. |
| Ablation champion | 8,0 % | 10,4 % par flux | 14,2 % class ; 16,3 % family, par bloc-trait | Grain différent : le bras 2 retire un trait entier (jusqu'à 14 flux), le bras 1 retirait un flux. |
| Ajout peu communs champion | — | 14,8 % | 16,4 % class ; 15,1 % family | Comparable : même geste, même ordre de grandeur. |
| Paires, verdict changé | 15,2 % (paires neutres) | 22,7 % | 16,1 % class ; 16,8 % family | Au bras 2, les paires sont choisies parmi les pivots les plus forts : taux gonflé par la sélection, nommé. |
| Annulation / synergie pure | — | 21,8 % / 3,2 % | 18,0 % / 1,5 % sous class | Même profil : l'annulation domine, la synergie est rare. |
| FULL champion : nuls et significatifs | — | 19 / 22 nuls, 0 significatif | 135 / 152 nuls par loupe, 9 et 4 significatifs katz27 à p = 1/34 | Nombre de cibles très différent (22 contre 152 par loupe) ; p au plancher de la grille dans les deux cas. |
| Katz pilote | 11,7 % (91 / 780) | 2,3 % | 2,5 % class ; 3,2 % family | Comparable : sur les champignons, Katz pilote rarement, contrairement aux systèmes du 6 décembre. |
| Significatifs katz27 contre agents28 | 106 → 97 (12 perdus, 3 gagnés) | 18 = 18 | 102 → 121 class ; 107 → 116 family | Le sens du déplacement change selon le système : perte nette le 6 décembre, aucun changement au bras 1, gain net au bras 2. |
| Concordance des moteurs | 86,9 % (0 % sur l'Ising quantique) | 66,7 % | 84,7 % class ; 84,0 % family | Au bras 2, l'accord est porté par les doubles nuls (0 double structure sous class). Le taux seul ne dit pas sur quoi on s'accorde. |
| Tailles et saison | — | Absentes (que des mots) | Visibles, pas dominantes ; season pivot de tête sous family | C'est la nouveauté du bras 2 : premiers traits quasi mesurés, en intervalles du guide. |

Lecture simple de l'ensemble : ce qui se reproduit d'un terrain à
l'autre, c'est le **motif**, pas le niveau des taux. L'asymétrie
ajout/retrait, la concentration de la contextualité, l'annulation qui
domine la synergie, Katz qui pilote rarement sur les champignons :
ces motifs tiennent sur trois terrains différents. Les niveaux, eux,
dépendent du grain, du nombre de flux et de la taille de
l'échantillon. Comparer les niveaux sans nommer le grain serait une
erreur de lecture ; c'est pour cela que chaque ligne du tableau dit
pourquoi elle n'est pas directement comparable.

---

## 9. Les limites, chacune avec sa conséquence sur la lecture

1. **Ce sont des fiches de guide, pas des champignons mesurés.**
   Ensembles de valeurs possibles et intervalles de tailles du guide
   Hardin 1999, couleurs en mots humains, aucune mesure
   instrumentale. Conséquence : tout ce rapport décrit la structure
   des fiches. Rien ici ne se transfère tel quel à des spécimens
   réels.
2. **173 espèces, sous le plancher calibré de 300.** La calibration du
   6 décembre a établi que l'instrument tient son taux d'erreur à
   partir de n ≥ 300 sur les systèmes testés ; à n = 100 autocorrélé,
   il casse même en variante katz27. Conséquence : aucun claim FWER,
   aucune affirmation confirmatoire. Descriptif seulement.
3. **La grille des p est grossière.** 33 substituts donnent un pas de
   1/34 ≈ 0,0294. Conséquence : « significatif » veut dire « au
   premier pas, juste sous la barre α = 0,03 ». On ne peut pas
   classer les significatifs entre eux par force.
4. **Le contexte est presque aussi grand que l'échantillon.** 151
   flux de contexte pour 173 espèces : la part que le contexte
   explique est fortement contrainte, le résidu est petit.
   Conséquence : beaucoup de doubles nuls, et des taux d'ablation au
   grain fin qui ne se comparent pas directement au bras 1 (contexte
   21, n = 357).
5. **Les trous du guide sont massifs et structurés.** 9 traits ont
   des manquants, jusqu'à 94,8 % pour veil-type. Leurs indicateurs
   `__manquant` sont les pivots de tête du moteur 1. Conséquence : le
   signal le plus fort du système est la structure des absences du
   guide. Le lire comme un effet biologique serait une erreur.
6. **La classe « p » mélange poison et inconnu.** Fusion faite par
   les auteurs du dataset. Conséquence : la loupe class oppose
   « comestible certain » à « tout le reste », pas « comestible » à
   « vénéneux ».
7. **L'encodage est un choix, gelé mais un choix.** E1 éclate les
   traits en flux binaires ; R1 éclate les tailles en min, max,
   largeur. La sensibilité à l'encodage a déjà été prouvée sur le
   dataset de 1987 le 27 octobre 2026. Conséquence : un autre
   encodage donnerait d'autres taux. Les motifs qui survivent à
   plusieurs encodages et plusieurs terrains sont les seuls à prendre
   au sérieux, et encore, en descriptif.
8. **Deux loupes seulement.** Le design complet (chaque flux comme
   loupe) était infaisable en temps de calcul ; l'adaptation a été
   nommée avant le lancement. Conséquence : on ne sait pas ce que
   donneraient les 151 autres points de vue.
9. **L'ordre des lignes est celui du fichier.** Arbitraire, nommé. Le
   moteur 1 trie par la loupe ; le champion garde l'ordre du fichier
   et y est sensible. Conséquence : une partie de ce que voit le
   champion peut tenir à cet ordre. La sensibilité à l'ordre n'a pas
   été testée dans ce bras ; ce serait un nouveau protocole.
10. **Les paires sont sélectionnées.** Top-5 pivots par cible.
    Conséquence : leur taux de changement est gonflé par la
    sélection et ne se compare pas aux paires neutres du 6 décembre.
11. **Le nul du moteur 1 n'est pas calibré.** Les versions mélangées
    par blocs servent de comparaison interne, sans la calibration
    formelle du champion. Conséquence : les verdicts moteur 1 se
    lisent en relatif (changements, pivots, concentration), pas en
    probabilités.
12. **Ce qui manque dans les données** : spécimens mesurés, date et
    lieu par observation, chimie, microscopie des spores, ADN,
    couleur mesurée, odeur (variable absente de ce dataset). Aucun de
    ces manques ne peut être comblé par le calcul.

---

## 10. Suites proposées — décisions de Zackary

1. **Publication complète**, selon le décret du 8 décembre 2026
   « toujours tout publier » : nouveau dépôt dédié structuré, README
   en français et en anglais avec reproduction pas à pas, rapport,
   protocole, provenance, données, résultats agrégés et checkpoints
   individuels, figures, code, `MANIFEST_SHA256.txt`, archive zip
   complète en Release. Nom proposé :
   `universal-log-mushroom-173-tension`. Rien n'est publié avant le
   mot de Zackary sur le nom. Cette version claire du rapport devrait
   faire partie du dépôt, à côté du rapport original.
2. **Aucune suite de calcul lancée.** Les lectures ci-dessus sont
   descriptives. Toute relance — autre encodage, sensibilité à
   l'ordre des lignes, bras sur spécimens mesurés — demanderait un
   nouveau protocole gelé et le go de Zackary.

---

## 11. Où est chaque fichier, et comment reproduire

Tout vit dans `~/workspace/mushroom-173/`.

| Fichier ou dossier | Ce que c'est |
|---|---|
| `RAPPORT.md` | Le rapport original de la campagne, dense, intact. |
| `RAPPORT_CLAIR.md` | Ce document, la version claire. Mêmes chiffres, explications ajoutées. |
| `Champignons_173_especes_Rapport.pdf` | Le PDF du rapport original. |
| `Champignons_173_especes_Rapport_clair.pdf` | Le PDF de cette version claire. |
| `PROTOCOLE.md` | Le protocole gelé avant le lancement : question, encodages, design, comptes gelés, lecture gelée, limites. |
| `PROVENANCE.md` | La provenance complète : source, licence, nature des lignes, manquants, hachages, ce qui manque. |
| `data_raw/` | L'archive UCI 848 telle que téléchargée le 8 décembre 2026. |
| `data/mushrooms_173_encoded.csv` | Les données encodées : 173 lignes, 156 colonnes. SHA-256 `7ecb60be8f07ce9d27c8d3b0156b292d0f49117aa662b9e1c2c4683c9fd59024`. |
| `data/mapping_encodage.json` | La table d'encodage : quel flux vient de quel trait. SHA-256 `2a68916baa8c2e5eecbceb99d4d3fb823cc50fd008094f8e3a8359ac2d1b6060`. |
| `preparer_donnees.py` | Le script qui transforme le fichier UCI en données encodées (E1 + R1 + peu communs). |
| `Universal-Log-V8-11-3-Agents-Monolith-tension-grammar-1.py` | Le moteur 1, copié tel quel du bras 1, non modifié. |
| `Universal-Log-V8-11-3-Agents-Monolith-tension-grammar.py` | Le champion, copié tel quel du bras 1, non modifié. |
| `run_moteur1_rotations.py` | Le lanceur de l'étape moteur 1. |
| `run_paires_top5.py` | Le lanceur de l'étape paires. |
| `run_champion.py` | Le lanceur de l'étape champion. |
| `run_campaign.sh` | Le lanceur reprenable des trois étapes, dans l'ordre. |
| `results/moteur1_rotations_signatures.csv` | Les 47 424 signatures moteur 1. SHA-256 `e7711b98710e82d480dbd6cd8a08b880c9050a4bd62b5ca1805c779838a9f7d9`. |
| `results/moteur1_paires_top5.csv` | Les 3 040 paires. SHA-256 `6d1c4b8c50b671911a187ac32c0b10cbddc8f7c828472855af4cc04d90f0aca6`. |
| `results/champion_signatures.csv` | Les 7 600 signatures champion. SHA-256 `6dafd83638ff48fc84ca83ee08d575d627239bc8fe670cf306627cdb3636a1d9`. |
| `results/moteur1/`, `results/paires/`, `results/champion/` | Les checkpoints individuels, un fichier par (loupe, cible) : 304 par étape, plus 2 agrégats moteur 1. |
| `analyse_resultats.py` et `analyse_resultats.json` | Le script d'analyse et tous les chiffres calculés, en JSON. Chaque taux de ce rapport vient de là. |
| `figures/` | Les trois figures de ce rapport. |
| `build_rapport.py` | Le script qui produit les figures, le PDF original, le manifeste et le zip. |
| `campaign.log` | Le journal de la campagne, heures en UTC. SHA-256 `c43e88a6cffb1199d83230cac23a62f01a2e974476e0e9fb599a26f6d04bdba8`. |
| `MANIFEST_SHA256.txt` | Le manifeste SHA-256 des fichiers du dépôt de campagne. |
| `champignons_173_especes_resultats.zip` | L'archive complète : 944 fichiers, checkpoints inclus. |

### Reproduire, pas à pas

1. Télécharger le dataset UCI 848 depuis
   https://archive.ics.uci.edu/static/public/848/secondary+mushroom+dataset.zip
   et vérifier les hachages donnés dans `PROVENANCE.md`.
2. Lancer `preparer_donnees.py` : il produit
   `data/mushrooms_173_encoded.csv` et `data/mapping_encodage.json`.
   Vérifier leurs SHA-256 ci-dessus.
3. Lancer la campagne : `bash run_campaign.sh` dans le dossier. Les
   trois étapes tournent dans l'ordre, avec checkpoints par (loupe,
   cible). Le lanceur est reprenable : relancé après une interruption,
   il saute le travail déjà fait. Prévoir environ 4,9 heures de calcul
   pur sur la machine de campagne (2 vCPU), hors redémarrages.
4. Vérifier les comptes : 47 424, 3 040, 7 600, total 58 064, et les
   SHA-256 des trois CSV de résultats ci-dessus.
5. Lancer `analyse_resultats.py` : il recalcule tous les taux,
   pivots, concordances et listes de ce rapport dans
   `analyse_resultats.json`.
6. Figures et PDF : `python3 build_rapport.py figures`, puis le PDF
   avec l'environnement qui contient reportlab (voir l'en-tête du
   script). Le PDF de cette version claire est produit par
   `build_rapport_clair.py`, sur la même voie.

### Hachage de ce document

Le SHA-256 du PDF de cette version claire,
`Champignons_173_especes_Rapport_clair.pdf`, est calculé après sa
génération et consigné à la fin de `RAPPORT_CLAIR.md`. Il ne peut pas
être écrit dans le PDF lui-même : ajouter le hachage dans le fichier
changerait le fichier, donc le hachage.

— TagPrint, 8 décembre 2026. Version claire écrite à la demande de
Zackary, sans enlever aucun détail du rapport original.

---

*Ajout post-génération (cette ligne et la suivante ne sont pas dans le
PDF, pour la raison expliquée à la section 11) : SHA-256 de
`Champignons_173_especes_Rapport_clair.pdf` (26 pages) =
`026adc674253e66fd8f41c78b8df28cb2f7f1a8dbb0f6edd305b53a00b23ef15`.*
