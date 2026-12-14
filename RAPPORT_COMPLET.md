# Champignons, bras 2 — 173 espèces passées dans l'instrument

## Rapport complet du 8 décembre 2026 — version la plus claire et la plus détaillée

Ce document est la troisième version du même rapport. Il contient
**tout** ce que contenaient le rapport original (`RAPPORT.md`, dense)
et la version claire (`RAPPORT_CLAIR.md`, 11 117 mots, 26 pages),
**plus** les approfondissements demandés ensuite : les données en
profondeur (les 23 familles, les 23 colonnes une par une, le tableau
complet trait → flux, des lignes d'espèces réelles encodées pas à
pas), l'instrument en profondeur (comment chaque moteur calcule son
verdict, les 29 agents nommés, l'histoire de la calibration), chaque
étape racontée avec son arithmétique et la chronologie réelle de la
campagne, les tableaux de résultats complets (pivots, cibles
sensibles, verdicts non nuls, significatifs, transitions, pilotes,
désaccords nommés un par un), quatre études de cas travaillées de bout
en bout, l'histoire des campagnes précédentes racontée assez pour
comprendre les comparaisons, une foire aux questions, et la
reproduction complète pas à pas avec inventaire chiffré.

Aucun chiffre n'a été enlevé. Aucun résultat n'a été changé. Aucun
code moteur n'a été touché. Aucun calcul n'a été relancé pour écrire
cette version : tous les tableaux nouveaux sont extraits des fichiers
de résultats existants (`analyse_resultats.json` et les trois CSV de
signatures), et les effectifs ont été revérifiés par script contre
les fichiers sources. Quand un détail n'est pas dans les fichiers, le
texte le dit au lieu de l'estimer.

Une correction de lecture par rapport à la version claire, nommée ici
pour ne rien cacher : le flux `season__s` signifie « présent au
**printemps** » (s = spring dans les métadonnées du fichier), et non
« en été » comme la version claire l'écrivait une fois. Le flux, le
chiffre et le verdict sont inchangés ; seul le mot français était
faux. Les codes de saison sont : s = printemps (spring), u = été
(summer), a = automne (autumn), w = hiver (winter).

**Le verdict en une phrase :** la campagne est complète, les comptes
sont exacts (58 064 évaluations), et le fait le plus solide est le
même qu'aux campagnes précédentes — ajouter au contexte des
informations peu communes change la conclusion plus souvent que
retirer une information ordinaire. Le reste est descriptif : on
cartographie, on ne prédit rien.

---

## Guide de lecture — qui devrait lire quoi, dans quel ordre

Ce rapport est long parce qu'il ne cache rien. Personne n'est obligé
de tout lire. Voici trois niveaux de lecture, du plus court au plus
complet. Les durées sont des estimations de lecture attentive pour un
lecteur qui découvre le sujet ; elles ne sont pas mesurées.

### Niveau 1 — 5 minutes : le verdict et les cinq faits

Lire : le verdict en une phrase ci-dessus, puis la section 1
« Résumé en langage simple » (qu'est-ce qu'on a fait, l'image de la
photo de groupe, les cinq faits, ce que ce travail ne dit pas).
C'est assez pour savoir ce qui a été fait, ce qui a été trouvé, et
quelles sont les limites de lecture. C'est le niveau à lire avant
toute décision.

### Niveau 2 — 30 minutes : comprendre les résultats

Lire, dans l'ordre : section 1 (résumé), section 2 (glossaire — on
peut le survoler et y revenir quand un mot bloque), section 3 (les
données : d'où ça vient, ce que c'est, ce que ce n'est pas), section
4 (la méthode : les deux loupes, les trois étapes, comment lire un
taux), puis section 5 (les neuf résultats, un par un, chacun avec sa
question, son chiffre, son exemple, son sens et son non-sens).
À la fin de ce niveau, chaque chiffre du résumé est compris et
situé.

### Niveau 3 — tout : vérifier, reproduire, contester

Lire en plus : l'approfondissement des données (section 3A : les 23
familles avec effectifs par classe, les 23 colonnes une par une avec
leurs valeurs observées et leurs manquants, le tableau complet trait
→ flux qui totalise 151, trois espèces réelles encodées pas à pas),
l'instrument en profondeur (section 4A : le résidu ridge, les quatre
mesures du moteur 1 et la règle exacte de son verdict, les 29 agents
du champion regroupés par famille d'idée, les substituts IAAFT, le
MaxT, pourquoi Katz est exclu de katz27 mais gardé parmi les agents,
l'histoire de la calibration), les étapes et la chronologie réelle
(section 4B), le détail complet (section 6), les tableaux complets et
les études de cas (section 6A), les deux loupes côte à côte (section
7), les comparaisons historiques racontées (sections 8 et 8A), les
limites (section 9), la FAQ (section 9A), et la reproduction pas à
pas avec inventaire (section 11 et 11A).

### Combien de temps par section, à titre indicatif

| Section | Contenu | Temps indicatif |
|---|---|---|
| Guide + verdict | Ce guide, le verdict en une phrase | 2 minutes |
| 1. Résumé simple | Le travail et les cinq faits | 5 minutes |
| 2. Glossaire | Tous les mots, les verdicts, les flux peu communs | 10 minutes (ou en consultation) |
| 3. Les données | Provenance, nature des lignes, trous du guide, encodage | 10 minutes |
| 3A. Données en profondeur | Familles, colonnes, trait → flux, exemples d'espèces | 15 minutes |
| 4. La méthode | Protocole gelé, deux loupes, trois étapes, lire un taux | 10 minutes |
| 4A. L'instrument | Moteur 1, champion, 29 agents, IAAFT, MaxT, calibration | 20 minutes |
| 4B. Étapes et chronologie | Arithmétique complète, déroulement réel du 8 décembre | 10 minutes |
| 5. Les neuf résultats | Question → chiffre → exemple → sens → non-sens | 25 minutes |
| 6. Détail complet | Tous les verdicts, transitions, pivots | 10 minutes |
| 6A. Tableaux complets et cas | Top-30, top-20, désaccords nommés, 4 études de cas | 25 minutes |
| 7. Les deux loupes | Tableau côte à côte | 3 minutes |
| 8 + 8A. Comparaisons | Bras 1 et 6 décembre racontés, tableau maître | 15 minutes |
| 9. Limites | 12 limites avec conséquences | 8 minutes |
| 9A. FAQ | Questions d'un lecteur, réponses honnêtes | 8 minutes |
| 10. Suites | Décisions de Zackary | 2 minutes |
| 11 + 11A. Fichiers et reproduction | Inventaire, commandes exactes, hachages | 10 minutes |

### Comment ce document est construit, pour s'y retrouver

Les sections 1 à 11 reprennent la version claire, mot pour mot pour
l'essentiel, parce qu'elle était déjà écrite pour être comprise. Les
approfondissements nouveaux sont insérés à leur place logique et
portent une lettre : 3A après les données, 4A et 4B après la méthode,
6A après le détail complet, 8A après les comparaisons, 9A après les
limites, 11A après les fichiers. Un lecteur qui a déjà lu la version
claire peut donc lire seulement les sections avec une lettre et
obtenir exactement ce qui a été ajouté.

Trois conventions dans tout le document. Premièrement, chaque taux
est donné avec son numérateur et son dénominateur : « 5,6 % (1 281
sur 22 952) », jamais le pourcentage seul. Deuxièmement, les noms de
flux sont écrits exactement comme dans les fichiers, en caractères
`monospace` : `gill-color__p` se retrouve tel quel dans les CSV.
Troisièmement, « descriptif » veut toujours dire la même chose : on
décrit ce que l'instrument voit sur ce système, sans affirmation
statistique confirmatoire, parce que 173 espèces sont sous le
plancher calibré de 300 lignes.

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


### 3A. Les données en profondeur — familles, colonnes, flux, espèces réelles

Cette section donne les données en entier, telles qu'elles sont dans
les fichiers. Tous les effectifs ci-dessous ont été recomptés par
script sur `data_raw/MushroomDataset/primary_data.csv` (173 lignes,
séparateur point-virgule) et croisés avec
`data/mapping_encodage.json` et `data/mushrooms_173_encoded.csv`
(173 lignes, 156 colonnes). Les sommes tombent juste : 23 familles,
173 espèces, 77 comestibles certains et 96 vénéneux ou inconnus,
151 flux traits.

#### 3A.1 Les 23 familles, avec leurs effectifs par classe

La loupe family trie les espèces par famille. Les familles sont très
inégales : la plus grosse (Tricholoma, 43 espèces) vaut le quart de
l'échantillon, et 6 familles n'ont qu'une seule espèce. Cela compte
pour la lecture : sous la loupe family, une famille d'une espèce est
un point isolé dans l'ordre de tri, et la famille Tricholoma forme un
long bloc. Le tableau donne, pour chaque famille, le nombre
d'espèces comestibles certaines (e) et vénéneuses ou inconnues (p) —
rappel : « p » mélange poison certain et comestibilité inconnue,
fusion des auteurs du dataset.

| Famille (nom du guide, en anglais) | Espèces | Comestible certain (e) | Vénéneux ou inconnu (p) | Part des 173 |
|---|---|---|---|---|
| Tricholoma Family | 43 | 23 | 20 | 24,9 % |
| Russula Family | 27 | 11 | 16 | 15,6 % |
| Bolete Family | 14 | 11 | 3 | 8,1 % |
| Ink Cap Family | 13 | 6 | 7 | 7,5 % |
| Cortinarius Family | 11 | 0 | 11 | 6,4 % |
| Amanita Family | 8 | 3 | 5 | 4,6 % |
| Wax Gill Family | 8 | 4 | 4 | 4,6 % |
| Stropharia Family | 8 | 1 | 7 | 4,6 % |
| Entoloma Family | 7 | 1 | 6 | 4,0 % |
| Bracket Fungi | 7 | 1 | 6 | 4,0 % |
| Mushroom Family | 5 | 4 | 1 | 2,9 % |
| Lepiota Family | 3 | 2 | 1 | 1,7 % |
| Bolbitius Family | 3 | 1 | 2 | 1,7 % |
| Paxillus Family | 3 | 0 | 3 | 1,7 % |
| Chanterelle Family | 3 | 3 | 0 | 1,7 % |
| Pluteus Family | 2 | 2 | 0 | 1,2 % |
| Oyster Mushroom Family | 2 | 2 | 0 | 1,2 % |
| Crepidotus Family | 1 | 0 | 1 | 0,6 % |
| Hydnum Family | 1 | 1 | 0 | 0,6 % |
| Ear-Pick Family | 1 | 0 | 1 | 0,6 % |
| Saddle-Cup Family | 1 | 0 | 1 | 0,6 % |
| Morel Family | 1 | 1 | 0 | 0,6 % |
| Jelly Discs Family | 1 | 0 | 1 | 0,6 % |
| **Total** | **173** | **77** | **96** | **100 %** |

Lecture simple : la comestibilité n'est pas répartie au hasard entre
familles — certaines familles sont presque entièrement d'un côté.
C'est exactement le genre de structure que les deux loupes regardent
différemment : trier par classe met ces blocs en évidence d'une
façon, trier par famille d'une autre.

#### 3A.2 Les 23 colonnes d'origine, une par une

Le fichier d'origine a 23 colonnes : la famille, le nom, la classe,
17 traits en mots (ensembles de valeurs possibles) et 3 tailles
(intervalles). Le tableau donne pour chacune : sa signification en
français simple, les valeurs réellement observées dans le fichier
avec, entre parenthèses, le nombre d'espèces où chaque valeur
apparaît dans l'ensemble du guide (une espèce peut porter plusieurs
valeurs pour un même trait, donc la somme des parenthèses peut
dépasser 173), et le nombre de manquants.

Deux précisions avant le tableau. Les codes d'une lettre viennent du
guide et de ses métadonnées (`primary_data_meta.txt`) : par exemple
pour les couleurs, n = brun (brown), b = chamois (buff), g = gris,
r = vert, p = rose, u = violet, e = rouge, w = blanc, y = jaune,
l = bleu, o = orange, k = noir, et f = aucun (none) quand le trait
peut être absent. Deux valeurs observées ne sont pas dans la liste
des métadonnées : Cap-surface « d » (18 espèces) et stem-root « f »
(3 espèces) ; elles ont été gardées telles quelles, nommées, sans
inventer leur signification. Pour veil-type, les métadonnées listent
p (partiel) et u (universel), mais seule la valeur u est observée,
chez 9 espèces ; les 164 autres n'ont rien.

| # | Colonne du fichier d'origine | Signification en français simple | Valeurs observées dans le fichier | Manquants |
|---|---|---|---|---|
| 1 | `family` | Famille de l'espèce (loupe family) | 23 valeurs distinctes | 0 / 173 (0,0 %) |
| 2 | `name` | Nom commun anglais — identifiant, exclu | 173 valeurs distinctes | 0 / 173 (0,0 %) |
| 3 | `class` | Comestibilité : e = comestible certain, p = vénéneux ou inconnu | e (77), p (96) | 0 / 173 (0,0 %) |
| 4 | `cap-diameter` | Diamètre du chapeau, en cm (intervalle) | intervalles [min, max] ; 172 intervalles, 1 valeur unique (moyenne écrite) | 0 / 173 (0,0 %) |
| 5 | `cap-shape` | Forme du chapeau | b (23), c (8), f (74), o (12), p (15), s (36), x (110) | 0 / 173 (0,0 %) |
| 6 | `Cap-surface` | Surface du chapeau | d (18), e (11), g (16), h (26), i (9), k (10), l (4), s (33), t (37), w (8), y (23) | 40 / 173 (23,1 %) |
| 7 | `cap-color` | Couleur du chapeau | b (7), e (25), g (28), k (9), l (6), n (110), o (22), p (11), r (13), u (10), w (35), y (44) | 0 / 173 (0,0 %) |
| 8 | `does-bruise-or-bleed` | Bleuit ou saigne quand on le froisse / le coupe | f (143), t (30) | 0 / 173 (0,0 %) |
| 9 | `gill-attachment` | Attache des lamelles au pied | a (40), d (33), e (16), f (10), p (17), s (16), x (21) | 28 / 173 (16,2 %) |
| 10 | `gill-spacing` | Espacement des lamelles | c (70), d (22), f (10) | 71 / 173 (41,0 %) |
| 11 | `gill-color` | Couleur des lamelles | b (5), e (6), f (10), g (23), k (15), n (47), o (13), p (28), r (8), u (7), w (73), y (44) | 0 / 173 (0,0 %) |
| 12 | `stem-height` | Hauteur du pied, en cm (intervalle) | intervalles [min, max] ; 170 intervalles, 3 valeur unique (moyenne écrite) | 0 / 173 (0,0 %) |
| 13 | `stem-width` | Épaisseur du pied, en mm (intervalle) | intervalles [min, max] ; 162 intervalles, 11 valeur unique (moyenne écrite) | 0 / 173 (0,0 %) |
| 14 | `stem-root` | Forme de la base du pied (racine) | b (9), c (2), f (3), r (4), s (9) | 146 / 173 (84,4 %) |
| 15 | `stem-surface` | Surface du pied | f (3), g (5), h (2), i (14), k (5), s (19), t (8), y (15) | 108 / 173 (62,4 %) |
| 16 | `stem-color` | Couleur du pied | b (1), e (11), f (3), g (14), k (4), l (2), n (70), o (12), p (4), r (4), u (7), w (74), y (32) | 0 / 173 (0,0 %) |
| 17 | `veil-type` | Type de voile | u (9) | 164 / 173 (94,8 %) |
| 18 | `veil-color` | Couleur du voile | e (1), k (1), n (2), u (1), w (16), y (2) | 152 / 173 (87,9 %) |
| 19 | `has-ring` | Présence d'un anneau sur le pied | f (130), t (43) | 0 / 173 (0,0 %) |
| 20 | `ring-type` | Type d'anneau | e (8), f (137), g (5), l (6), m (1), p (5), r (5), z (6) | 7 / 173 (4,0 %) |
| 21 | `Spore-print-color` | Couleur de la sporée (empreinte de spores) | g (1), k (7), n (3), p (4), r (1), u (1), w (4) | 155 / 173 (89,6 %) |
| 22 | `habitat` | Habitat | d (151), g (38), h (13), l (18), m (17), p (2), u (1), w (1) | 0 / 173 (0,0 %) |
| 23 | `season` | Saison de présence | a (168), s (23), u (140), w (41) | 0 / 173 (0,0 %) |

#### 3A.3 De chaque trait à ses flux : le tableau complet, total 151

L'encodage gelé transforme les 20 traits en 151 flux. Rappel des deux
règles. **E1**, pour un trait en mots : un flux binaire par valeur
observée (1 si le guide dit que l'espèce peut avoir cette valeur, 0
sinon), plus un flux `__nb_modalites` qui compte combien de valeurs
l'espèce porte pour ce trait, plus un flux `__manquant` si le trait
a des trous dans le guide. **R1**, pour une taille en intervalle :
trois flux, `__min`, `__max` et `__largeur` (max moins min ; valeur
unique écrite dans le guide = moyenne, reprise min = max = cette
valeur, largeur 0).

Le tableau ci-dessous est la table complète, extraite de
`data/mapping_encodage.json`. La somme des flux traits vaut
exactement 151, vérifiée par script. Avec `class` et `family`, cela
fait 153 flux ; avec les 3 flux peu communs dérivés
(`rarete_moyenne`, `nb_modalites_rares`, `entropie_rang`), le fichier
encodé a 156 colonnes.

| Trait d'origine | Nombre de flux produits | Flux produits (noms exacts dans les fichiers) |
|---|---|---|
| `class` | 1 | `class` |
| `family` | 1 | `family` |
| `cap-shape` | 8 | `cap-shape__x`, `cap-shape__f`, `cap-shape__p`, `cap-shape__b`, `cap-shape__c`, `cap-shape__s`, `cap-shape__o`, `cap-shape__nb_modalites` |
| `Cap-surface` | 13 | `Cap-surface__g`, `Cap-surface__h`, `Cap-surface__t`, `Cap-surface__y`, `Cap-surface__e`, `Cap-surface__s`, `Cap-surface__l`, `Cap-surface__d`, `Cap-surface__w`, `Cap-surface__i`, `Cap-surface__k`, `Cap-surface__nb_modalites`, `Cap-surface__manquant` |
| `cap-color` | 13 | `cap-color__e`, `cap-color__o`, `cap-color__n`, `cap-color__g`, `cap-color__r`, `cap-color__w`, `cap-color__y`, `cap-color__p`, `cap-color__b`, `cap-color__u`, `cap-color__l`, `cap-color__k`, `cap-color__nb_modalites` |
| `does-bruise-or-bleed` | 3 | `does-bruise-or-bleed__f`, `does-bruise-or-bleed__t`, `does-bruise-or-bleed__nb_modalites` |
| `gill-attachment` | 9 | `gill-attachment__e`, `gill-attachment__a`, `gill-attachment__d`, `gill-attachment__s`, `gill-attachment__x`, `gill-attachment__p`, `gill-attachment__f`, `gill-attachment__nb_modalites`, `gill-attachment__manquant` |
| `gill-spacing` | 5 | `gill-spacing__c`, `gill-spacing__d`, `gill-spacing__f`, `gill-spacing__nb_modalites`, `gill-spacing__manquant` |
| `gill-color` | 13 | `gill-color__w`, `gill-color__n`, `gill-color__p`, `gill-color__u`, `gill-color__b`, `gill-color__g`, `gill-color__y`, `gill-color__r`, `gill-color__e`, `gill-color__o`, `gill-color__k`, `gill-color__f`, `gill-color__nb_modalites` |
| `stem-root` | 7 | `stem-root__s`, `stem-root__b`, `stem-root__r`, `stem-root__c`, `stem-root__f`, `stem-root__nb_modalites`, `stem-root__manquant` |
| `stem-surface` | 10 | `stem-surface__y`, `stem-surface__s`, `stem-surface__k`, `stem-surface__i`, `stem-surface__h`, `stem-surface__t`, `stem-surface__g`, `stem-surface__f`, `stem-surface__nb_modalites`, `stem-surface__manquant` |
| `stem-color` | 14 | `stem-color__w`, `stem-color__y`, `stem-color__n`, `stem-color__b`, `stem-color__u`, `stem-color__l`, `stem-color__r`, `stem-color__p`, `stem-color__e`, `stem-color__k`, `stem-color__g`, `stem-color__o`, `stem-color__f`, `stem-color__nb_modalites` |
| `veil-type` | 3 | `veil-type__u`, `veil-type__nb_modalites`, `veil-type__manquant` |
| `veil-color` | 8 | `veil-color__w`, `veil-color__y`, `veil-color__e`, `veil-color__n`, `veil-color__u`, `veil-color__k`, `veil-color__nb_modalites`, `veil-color__manquant` |
| `has-ring` | 3 | `has-ring__t`, `has-ring__f`, `has-ring__nb_modalites` |
| `ring-type` | 10 | `ring-type__g`, `ring-type__p`, `ring-type__e`, `ring-type__l`, `ring-type__f`, `ring-type__m`, `ring-type__r`, `ring-type__z`, `ring-type__nb_modalites`, `ring-type__manquant` |
| `Spore-print-color` | 9 | `Spore-print-color__w`, `Spore-print-color__p`, `Spore-print-color__k`, `Spore-print-color__r`, `Spore-print-color__u`, `Spore-print-color__n`, `Spore-print-color__g`, `Spore-print-color__nb_modalites`, `Spore-print-color__manquant` |
| `habitat` | 9 | `habitat__d`, `habitat__m`, `habitat__g`, `habitat__h`, `habitat__l`, `habitat__p`, `habitat__w`, `habitat__u`, `habitat__nb_modalites` |
| `season` | 5 | `season__u`, `season__a`, `season__w`, `season__s`, `season__nb_modalites` |
| `cap-diameter` | 3 | `cap-diameter__min`, `cap-diameter__max`, `cap-diameter__largeur` |
| `stem-height` | 3 | `stem-height__min`, `stem-height__max`, `stem-height__largeur` |
| `stem-width` | 3 | `stem-width__min`, `stem-width__max`, `stem-width__largeur` |
| **Total traits** | **151** | plus `class` et `family` = 153 flux, plus 3 flux peu communs dérivés = 156 colonnes encodées |

Un exemple pour lire ce tableau : `stem-color` (couleur du pied)
produit 14 flux — 13 couleurs observées plus `stem-color__nb_modalites`
— et pas d'indicateur manquant, parce que le guide renseigne la
couleur du pied pour les 173 espèces. À l'autre extrême, `veil-type`
ne produit que 3 flux : `veil-type__u` (9 espèces), `veil-type__nb_modalites`
et `veil-type__manquant` (164 espèces). Un flux presque constant
comme `veil-type__manquant` ne décrit presque pas les espèces entre
elles ; il décrit surtout le guide. C'est pour cela que ses
comportements de pivot et de cible doivent être lus comme de la
structure de fiche, pas comme de la biologie.

Les trois flux peu communs, en chiffres : sur les 173 espèces,
`rarete_moyenne` va de 0,29 à 0,86 (médiane 0,53),
`nb_modalites_rares` de 0 à 6 (médiane 1), `entropie_rang` de 0,16 à
0,28 (médiane 0,24). Ce sont des résumés de rareté calculés sur les
17 traits en mots, sans aucune information de classe ni de famille,
avec des fréquences calculées sur tout l'échantillon — nommé,
descriptif.

#### 3A.4 Trois espèces réelles, encodées pas à pas

Pour que l'encodage ne reste pas abstrait, voici trois lignes réelles
du fichier : une espèce vénéneuse très connue (Fly Agaric,
l'amanite tue-mouches), une espèce comestible de la même famille (The
Blusher, l'amanite rougissante), et l'unique espèce d'une famille à
un seul membre (Soft Slipper Toadstool, famille Crepidotus). Pour
chacune : la fiche telle qu'elle est écrite dans le fichier
d'origine, puis ce qu'elle devient après encodage — la liste des
flux binaires qui valent 1, les trois tailles en min/max/largeur, et
les trois flux peu communs.

**Fly Agaric** — Amanita Family, classe p (vénéneux ou inconnu). Fiche d'origine, telle qu'écrite dans le fichier :

| Colonne | Valeur dans le guide |
|---|---|
| `family` | Amanita Family |
| `name` | Fly Agaric |
| `class` | p |
| `cap-diameter` | [10, 20] |
| `cap-shape` | [x, f] |
| `Cap-surface` | [g, h] |
| `cap-color` | [e, o] |
| `does-bruise-or-bleed` | [f] |
| `gill-attachment` | [e] |
| `gill-spacing` | (manquant) |
| `gill-color` | [w] |
| `stem-height` | [15, 20] |
| `stem-width` | [15, 20] |
| `stem-root` | [s] |
| `stem-surface` | [y] |
| `stem-color` | [w] |
| `veil-type` | [u] |
| `veil-color` | [w] |
| `has-ring` | [t] |
| `ring-type` | [g, p] |
| `Spore-print-color` | (manquant) |
| `habitat` | [d] |
| `season` | [u, a, w] |

Après encodage : `class` = 0, `family` = 0 (code par ordre d'apparition). Flux binaires qui valent 1 (33 flux) : `cap-shape__x`, `cap-shape__f`, `Cap-surface__g`, `Cap-surface__h`, `cap-color__e`, `cap-color__o`, `does-bruise-or-bleed__f`, `does-bruise-or-bleed__nb_modalites`, `gill-attachment__e`, `gill-attachment__nb_modalites`, `gill-spacing__manquant`, `gill-color__w`, `gill-color__nb_modalites`, `stem-root__s`, `stem-root__nb_modalites`, `stem-surface__y`, `stem-surface__nb_modalites`, `stem-color__w`, `stem-color__nb_modalites`, `veil-type__u`, `veil-type__nb_modalites`, `veil-color__w`, `veil-color__nb_modalites`, `has-ring__t`, `has-ring__nb_modalites`, `ring-type__g`, `ring-type__p`, `Spore-print-color__manquant`, `habitat__d`, `habitat__nb_modalites`, `season__u`, `season__a`, `season__w`. Tailles en min/max/largeur : `cap-diameter__min` = 10.0, `cap-diameter__max` = 20.0, `cap-diameter__largeur` = 10.0, `stem-height__min` = 15.0, `stem-height__max` = 20.0, `stem-height__largeur` = 5.0, `stem-width__min` = 15.0, `stem-width__max` = 20.0, `stem-width__largeur` = 5.0. Flux peu communs dérivés : `rarete_moyenne` = 0,722, `nb_modalites_rares` = 2,000, `entropie_rang` = 0,226.

**The Blusher** — Amanita Family, classe e (comestible certain). Fiche d'origine, telle qu'écrite dans le fichier :

| Colonne | Valeur dans le guide |
|---|---|
| `family` | Amanita Family |
| `name` | The Blusher |
| `class` | e |
| `cap-diameter` | [5, 15] |
| `cap-shape` | [x, f] |
| `Cap-surface` | (manquant) |
| `cap-color` | [n] |
| `does-bruise-or-bleed` | [t] |
| `gill-attachment` | (manquant) |
| `gill-spacing` | (manquant) |
| `gill-color` | [w] |
| `stem-height` | [7, 15] |
| `stem-width` | [10, 25] |
| `stem-root` | [b] |
| `stem-surface` | (manquant) |
| `stem-color` | [w] |
| `veil-type` | [u] |
| `veil-color` | [w] |
| `has-ring` | [t] |
| `ring-type` | [g] |
| `Spore-print-color` | (manquant) |
| `habitat` | [d] |
| `season` | [u, a] |

Après encodage : `class` = 1, `family` = 0 (code par ordre d'apparition). Flux binaires qui valent 1 (31 flux) : `class`, `cap-shape__x`, `cap-shape__f`, `Cap-surface__manquant`, `cap-color__n`, `cap-color__nb_modalites`, `does-bruise-or-bleed__t`, `does-bruise-or-bleed__nb_modalites`, `gill-attachment__manquant`, `gill-spacing__manquant`, `gill-color__w`, `gill-color__nb_modalites`, `stem-root__b`, `stem-root__nb_modalites`, `stem-surface__manquant`, `stem-color__w`, `stem-color__nb_modalites`, `veil-type__u`, `veil-type__nb_modalites`, `veil-color__w`, `veil-color__nb_modalites`, `has-ring__t`, `has-ring__nb_modalites`, `ring-type__g`, `ring-type__nb_modalites`, `Spore-print-color__manquant`, `habitat__d`, `habitat__nb_modalites`, `season__u`, `season__a`, `nb_modalites_rares`. Tailles en min/max/largeur : `cap-diameter__min` = 5.0, `cap-diameter__max` = 15.0, `cap-diameter__largeur` = 10.0, `stem-height__min` = 7.0, `stem-height__max` = 15.0, `stem-height__largeur` = 8.0, `stem-width__min` = 10.0, `stem-width__max` = 25.0, `stem-width__largeur` = 15.0. Flux peu communs dérivés : `rarete_moyenne` = 0,584, `nb_modalites_rares` = 1,000, `entropie_rang` = 0,233.

**Soft Slipper Toadstool** — Crepidotus Family, classe p (vénéneux ou inconnu). Fiche d'origine, telle qu'écrite dans le fichier :

| Colonne | Valeur dans le guide |
|---|---|
| `family` | Crepidotus Family |
| `name` | Soft Slipper Toadstool |
| `class` | p |
| `cap-diameter` | [2, 7] |
| `cap-shape` | [o] |
| `Cap-surface` | [s, t] |
| `cap-color` | [n, w] |
| `does-bruise-or-bleed` | [f] |
| `gill-attachment` | (manquant) |
| `gill-spacing` | [c] |
| `gill-color` | [w] |
| `stem-height` | [0] |
| `stem-width` | [0] |
| `stem-root` | [f] |
| `stem-surface` | [f] |
| `stem-color` | [f] |
| `veil-type` | (manquant) |
| `veil-color` | (manquant) |
| `has-ring` | [f] |
| `ring-type` | [f] |
| `Spore-print-color` | [n] |
| `habitat` | [d] |
| `season` | [u, a] |

Après encodage : `class` = 0, `family` = 16 (code par ordre d'apparition). Flux binaires qui valent 1 (31 flux) : `cap-shape__o`, `cap-shape__nb_modalites`, `Cap-surface__t`, `Cap-surface__s`, `cap-color__n`, `cap-color__w`, `does-bruise-or-bleed__f`, `does-bruise-or-bleed__nb_modalites`, `gill-attachment__manquant`, `gill-spacing__c`, `gill-spacing__nb_modalites`, `gill-color__w`, `gill-color__nb_modalites`, `stem-root__f`, `stem-root__nb_modalites`, `stem-surface__f`, `stem-surface__nb_modalites`, `stem-color__f`, `stem-color__nb_modalites`, `veil-type__manquant`, `veil-color__manquant`, `has-ring__f`, `has-ring__nb_modalites`, `ring-type__f`, `ring-type__nb_modalites`, `Spore-print-color__n`, `Spore-print-color__nb_modalites`, `habitat__d`, `habitat__nb_modalites`, `season__u`, `season__a`. Tailles en min/max/largeur : `cap-diameter__min` = 2.0, `cap-diameter__max` = 7.0, `cap-diameter__largeur` = 5.0, `stem-height__min` = 0.0, `stem-height__max` = 0.0, `stem-height__largeur` = 0.0, `stem-width__min` = 0.0, `stem-width__max` = 0.0, `stem-width__largeur` = 0.0. Flux peu communs dérivés : `rarete_moyenne` = 0,690, `nb_modalites_rares` = 4,000, `entropie_rang` = 0,196.


Lecture simple de ces trois fiches : chaque espèce devient une ligne
de 156 nombres, dont une trentaine de 1 parmi les flux binaires. Les
ensembles du guide (« le chapeau peut être convexe ou plat »)
deviennent plusieurs 1 dans le même trait, et `__nb_modalites` compte
combien. Les trous du guide deviennent des 1 dans les flux
`__manquant`. Rien n'est inventé, rien n'est jeté ; mais la fiche
reste une fiche : elle dit ce que le guide affirme possible pour
l'espèce, pas ce qu'un spécimen précis montrait un jour donné.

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


### 4A. L'instrument en profondeur — comment chaque verdict est calculé

Les deux moteurs partagent la même première étape, puis divergent.
Cette section explique la mécanique, en langage simple mais sans
cacher les choix. Tout vient de la lecture du code des moteurs et des
runners, en lecture seule : aucun code n'a été modifié, aucun calcul
relancé.

#### 4A.1 L'étape commune : le résidu, « ce que le contexte n'explique pas simplement »

Pour une cible et un contexte donnés, on commence par enlever de la
cible la part que le contexte explique de façon linéaire et simple.
Concrètement, c'est une régression ridge : on cherche la combinaison
linéaire des flux de contexte qui approche le mieux la cible, avec une
très légère pénalité qui stabilise le calcul quand les flux de
contexte sont nombreux et corrélés entre eux. Ce qui reste, la cible
moins cette approximation, s'appelle le **résidu**. Les deux moteurs
ne regardent ensuite que le résidu : sa forme, son ordre, sa texture.

L'image simple : le contexte est un chœur qui chante une partie de la
mélodie de la cible. Le résidu, c'est ce que la cible chante encore
quand on a retiré la partie du chœur. Si le résidu ressemble à du
bruit sans forme, la conclusion est « rien de particulier ». S'il a
une forme que les versions de comparaison n'ont pas, la conclusion
devient un verdict non nul.

Ce que « contexte FULL de 151 flux pour n = 173 » implique
mécaniquement : la régression a 151 boutons à régler pour approcher
173 points. Elle peut donc approcher la cible de très près, et le
résidu devient petit et contraint. C'est nommé dès le protocole :
résidu ridge fortement contraint. Conséquence visible dans les
résultats : beaucoup de verdicts nuls et de doubles nuls, parce qu'il
reste peu de chose à mesurer une fois 151 flux pris en compte. Au
bras 1, le contexte FULL comptait 21 flux pour 357 lignes : le résidu
y était beaucoup moins contraint. C'est une des raisons pour
lesquelles les taux des deux bras ne se comparent pas directement.

L'ordre des espèces compte aussi. Le moteur 1 trie les espèces par la
loupe (par classe ou par famille) avant de mesurer le résidu : le
résidu devient une suite lue dans cet ordre, et les mesures de forme
dépendent de cet ordre. Le champion, lui, garde l'ordre du fichier,
arbitraire et nommé. Les deux moteurs ne lisent donc pas le résidu
dans le même ordre ; c'est une des raisons pour lesquelles ils
peuvent voir des structures différentes.

#### 4A.2 Le moteur 1 : quatre mesures, 100 mélanges, une règle de verdict

Le moteur 1 mesure quatre choses sur le résidu, qu'on appelle ses
quatre piliers :

- **dsat, la rugosité** (dimension de Higuchi) : à quel point la suite
  du résidu est rugueuse, pleine de détail à petite échelle. Lecture
  simple : un trait de crayon tremblé contre un trait lisse.
- **dcrit, l'ordre interne** (entropie de permutations) : à quel point
  les montées et descentes locales du résidu suivent des motifs
  réguliers plutôt que toutes les formes possibles.
- **ddiv, la dimension** (Levina–Bickel) : combien de dimensions il
  faut pour décrire la façon dont le résidu occupe l'espace, estimé
  par les distances aux plus proches voisins.
- **dnull, la pente spectrale** : comment l'énergie du résidu se
  répartit entre les variations lentes et les variations rapides. Ce
  pilier sert de référence ; il ne déclenche pas de verdict à lui
  seul dans la règle ci-dessous, mais son écart est mesuré et
  rapporté.

Chaque mesure est ensuite comparée à **100 versions mélangées** du
même résidu : on découpe la suite en blocs de 3 points consécutifs,
on mélange l'ordre des blocs, et on remesure. Le mélange par blocs
garde la texture locale mais brise l'ordre à grande échelle. Pour
chaque pilier, on calcule un écart réduit, le **z** : de combien
d'écarts-types la mesure réelle dépasse la moyenne des mélanges. Si
z > 2, le pilier « parle ».

La règle de verdict, exacte, dans l'ordre où le code l'applique :

1. Si aucun z ne dépasse 2 en valeur absolue : `NULL_CONTRADICTED`
   (« rien de particulier »).
2. Sinon, si ddiv et dsat parlent tous les deux (z > 2) :
   `TENSION_SPLIT` (dimension et rugosité tirent en même temps).
3. Sinon, si ddiv parle seul : `DIVERGENT`.
4. Sinon, si dcrit parle : `CRITICAL`.
5. Sinon, si dsat parle seul : `SATURATED`.
6. Sinon : `NULL_CONTRADICTED`.

Un exemple réel de chaque verdict, tiré des résultats de cette
campagne, avec les z qui l'ont produit :

- `NULL_CONTRADICTED` — l'immense majorité : 44 074 signatures sur
  47 424. Exemple : la cible `family` sous la loupe class, en FULL,
  a des z de 0,90 (dsat), −0,78 (dcrit), −1,28 (ddiv) : aucun pilier
  ne parle.
- `DIVERGENT` — `stem-height__max` (hauteur maximale du pied) sous
  class, en FULL : le pilier dimension parle seul.
- `SATURATED` — `gill-color__p` (lamelles roses possibles) sous
  class, en FULL : z_sat = 2,43, les autres piliers sous la barre.
  C'est aussi la cible la plus sensible de toute la campagne côté
  moteur 1 : 76,8 % des retraits changent son verdict.
- `TENSION_SPLIT` — `stem-root__f` et `stem-surface__f` sous class,
  en FULL : dimension et rugosité parlent ensemble.
- `CRITICAL` — une seule fois dans toute la campagne : cible
  `cap-shape__nb_modalites`, loupe family, contexte amputé du flux
  `Cap-surface__h`. Les z y sont : dsat 0,61, dcrit 2,05, ddiv −0,14,
  dnull 2,17. L'entropie de permutations dépasse juste la barre de 2,
  sans la dimension : verdict `CRITICAL`, au bord du seuil. Un cas
  unique, au bord, dans un contexte modifié : à lire comme une
  curiosité de cartographie, pas comme un signal.

Le nul du moteur 1 (les mélanges par blocs) n'a pas la calibration
formelle du champion ; c'est nommé dans les limites. Ses verdicts se
lisent donc en relatif : changements quand le contexte change, pivots,
concentration — pas en probabilités.

#### 4A.3 Le champion : 29 agents, 33 substituts, un test global

Le champion regarde le même résidu avec **29 estimateurs**, appelés
agents. Chacun mesure une propriété différente de la forme du
résidu. Ils sont regroupés en quatre familles d'idée, les quatre
classes du code :

| Famille d'idée | Ce qu'elle regarde, simplement | Agents |
|---|---|---|
| Saturation (courbes, rugosité) | À quel point la suite est rugueuse et remplit son espace, comme un trait de crayon qui sature la page. | Higuchi, DFA, Katz, Petrosian, Sevcik, BoxCounting, PermutationEntropy |
| Criticité (géométrie locale) | Comment les points du résidu se regroupent localement, distances aux voisins, transitions. | CorrelationD2, GrassbergerProcaccia, InformationD1, TwoNN, Danco, VisibilityGraph, FisherDimension |
| Divergence (haute dimension, complexité) | Combien de dimensions il faut pour décrire le résidu, et à quel point il est incompressible. | LevinaBickel, PCA_Participation, LocalPCA, GraphCluster, PersistentHomology, MFA, KolmogorovLZ |
| Nul et dynamique | Les propriétés de base : mémoire, entropie, spectre, asymétrie, queues de distribution. | Hurst, SampleEn, SpectralBeta, LyapunovRosenstein, MFDFASpectrum, Autocorr1, Skewness, Kurtosis |

Total : 7 + 7 + 7 + 8 = 29 agents. Aucun agent ne décide seul. Voici
comment la décision se prend.

**Les substituts IAAFT.** Pour chaque analyse, le champion fabrique
33 versions de substitution du résidu. IAAFT veut dire, en langage
simple : on fabrique des suites qui ont la même distribution de
valeurs et à peu près les mêmes corrélations de base que le résidu
réel, mais dont la structure fine — l'ordre précis, les motifs non
linéaires — est brouillée. L'image : on garde les mêmes notes et le
même volume général, on mélange la mélodie. Si le résidu réel se
distingue de ses 33 substituts, il contient quelque chose que la
distribution et les corrélations de base n'expliquent pas.

**Le MaxT, le test global.** Chaque agent donne une valeur sur le
réel et 33 valeurs sur les substituts. On met toutes ces valeurs sur
une échelle commune (écart à la médiane, divisé par une mesure de
dispersion robuste), puis on prend, pour le réel et pour chaque
substitut, le maximum des écarts sur tous les agents testés : c'est
le MaxT. La valeur p est la proportion, parmi le réel et les 33
substituts (34 valeurs), de ceux dont le MaxT est au moins aussi grand
que celui du réel. Le **pilote** est l'agent qui fournit le maximum
côté réel : celui qui décide du résultat. Prendre le maximum sur tous
les agents, et comparer à la distribution du maximum sous substituts,
est ce qui contrôle le fait de regarder 27 ou 28 agents à la fois :
on ne peut pas choisir après coup l'agent qui arrange.

**Pourquoi 28 agents dans agents28, et 27 dans katz27, alors qu'il y
en a 29 ?** Deux exclusions différentes, toutes deux écrites dans le
code avant cette campagne. Premièrement, SpectralBeta est marqué non
calibrable sous IAAFT : les substituts gardent à peu près le spectre,
donc un agent qui mesure le spectre ne peut pas être jugé contre eux.
Il est exclu du MaxT dans les deux variantes : 29 − 1 = 28, d'où
**agents28**. Deuxièmement, Katz est marqué sensible aux bords sous
IAAFT circulaire sur les processus autocorrélés : sur des séries où
les voisins se ressemblent, la fabrication des substituts peut
gonfler artificiellement la mesure de Katz et faire paraître le réel
plus extrême qu'il n'est. La variante principale **katz27** exclut
donc aussi Katz du MaxT : 28 − 1 = 27. Mais Katz reste parmi les 29
agents observés et rapportés ; seule sa place dans le test global
change. Les deux variantes sont calculées sur les mêmes analyses et
rapportées côte à côte, jamais fusionnées. Trois autres agents
(FisherDimension, Skewness, Kurtosis) sont invariants sous IAAFT à
amplitude exacte — les substituts gardent exactement leurs valeurs —
ce qui explique qu'ils ne pilotent jamais le MaxT dans cette
campagne : leur écart est nul par construction.

**Le verdict du champion** (`LINEAR_OR_STOCHASTIC_NULL`,
`NONLINEAR_STRUCTURE`, `DIM_ANOMALY_VS_SURROGATE`,
`INSUFFICIENT_VALID_SURROGATES`) vient d'une autre lecture que le
MaxT : la forme du résidu comparée aux substituts, pilier par pilier.
Verdict et significativité peuvent donc différer, et le rapport donne
les deux. Exemple réel déjà cité : `cap-diameter__max` sous class a
un verdict nul mais un p significatif dans les deux variantes.

#### 4A.4 D'où vient katz27 : l'histoire de la calibration, en résumé clair

La question « faut-il exclure Katz du test global ? » n'a pas été
tranchée sur les champignons. Elle a été tranchée avant, sur des
systèmes de calibration où la vérité était connue par construction.
Résumé clair de cette histoire, qui appartient à la campagne de
calibration du 6 décembre 2026 (dépôt public
`FindPrint/universal-log-v8113-calibration`) et non à ce bras :

- On a fabriqué des systèmes « nuls » où, par construction, il n'y a
  aucune structure à trouver, y compris des systèmes autocorrélés
  (où les voisins se ressemblent, comme dans beaucoup de données
  réelles). Sur ces systèmes, un instrument bien calibré ne doit
  presque jamais crier « significatif » : au seuil α = 0,03, environ
  3 % de faux positifs au plus.
- Avec Katz dans le MaxT (agents28), le taux de faux positifs
  gonflait sur les systèmes autocorrélés : l'instrument criait trop
  souvent là où il n'y avait rien. C'est la sensibilité aux bords
  décrite plus haut, mesurée en action.
- Sans Katz dans le MaxT (katz27, Katz gardé parmi les agents), le
  taux est revenu au niveau promis. La vérification s'est faite en
  deux phases sur des graines nouvelles, jamais réutilisées :
  phase B (graines de confirmation), puis phase C, 1 000 graines
  fraîches par système, quatre systèmes nuls. Le critère gelé avant
  les runs — borne supérieure de l'intervalle de Wilson au plus
  4,50 % à α = 0,03 — a été atteint sur les quatre systèmes, avec
  des bornes de 2,09 % à 2,95 % et un total poolé de 62 faux
  positifs sur 4 000 (1,55 %). La puissance, elle, n'a pas bougé :
  mêmes détections sur les systèmes où il y avait quelque chose à
  trouver.
- La même calibration a fixé le domaine de validité : à partir de
  300 lignes, l'instrument tient sa promesse ; à 100 lignes
  autocorrélées, il casse même en katz27. D'où la règle appliquée
  ici : 173 espèces, c'est sous le plancher, donc descriptif
  seulement, aucun claim FWER. Et d'où le statut des variantes :
  katz27 est la variante principale parce qu'elle a été validée hors
  échantillon ; agents28 reste le témoin, rapporté toujours à côté.

Sur les champignons du bras 2, Katz pilote rarement (2,5 % et 3,2 %)
et son exclusion crée plus de significatifs qu'elle n'en retire
(section 5.7). Cela ne contredit pas la calibration : la calibration
dit ce qui se passe sur des systèmes nuls connus, à n ≥ 300. Ici, on
est à n = 173, en descriptif, sur un système réel de fiches de guide.
Les deux lectures sont rapportées sans les mélanger.

---

### 4B. Chaque étape racontée pas à pas, avec la chronologie réelle

#### 4B.1 L'arithmétique complète des comptes

Le design tient en quelques nombres. Il y a 153 flux au total (151
flux traits + class + family). On choisit 2 loupes (class et family).
Sous chaque loupe, la loupe elle-même n'est pas une cible ; il reste
donc 152 cibles par loupe, et 2 × 152 = 304 paires (loupe, cible).
C'est le nombre de checkpoints par étape.

**Étape moteur 1.** Pour chaque paire (loupe, cible) : 1 signature en
contexte FULL (151 flux de contexte), puis 151 ablations (retirer
chaque flux de contexte, un par un), puis 4 ajouts (chaque flux peu
commun seul, puis les trois ensemble). Total par paire :
1 + 151 + 4 = 156 signatures. Total de l'étape :
304 × 156 = **47 424 signatures**. Décomposé : 304 FULL,
304 × 151 = 45 904 ablations, 304 × 4 = 1 216 ajouts.
47 424 = 304 + 45 904 + 1 216. Le compte tombe juste.

**Étape paires.** Pour chaque paire (loupe, cible), on prend les 5
flux dont le retrait seul a le plus changé le verdict de cette cible
(départage par la force du signal), et on forme toutes les paires de
ces 5 flux : 5 × 4 / 2 = 10 paires. Total : 304 × 10 = **3 040
paires**. Chaque paire est une signature moteur 1 avec deux flux
retirés d'un coup.

**Étape champion.** Pour chaque paire (loupe, cible) : 1 analyse FULL,
puis 20 ablations par bloc-trait (retirer d'un coup tous les flux
d'un trait ; le bloc de la cible n'est jamais retiré, et le bloc de
la loupe non plus ; il y a 22 blocs au total — 20 traits + class +
family — donc 20 retraits), puis 4 ajouts peu communs. Total par
paire : 1 + 20 + 4 = 25 analyses. Total de l'étape :
304 × 25 = **7 600 analyses**. Décomposé : 304 FULL,
304 × 20 = 6 080 ablations par bloc, 304 × 4 = 1 216 ajouts.

**Total campagne : 47 424 + 3 040 + 7 600 = 58 064 évaluations.**
Exactement les comptes gelés au protocole avant le lancement.

Pourquoi pas le design complet, chaque flux comme loupe à tour de
rôle, comme au bras 1 ? Il aurait demandé 153 loupes × 152 cibles ×
156 signatures = 3 627 936 signatures moteur 1. Au coût mesuré avant
le lancement (0,14 seconde par signature moteur 1, 1,39 seconde par
analyse champion, micro-bancs du 8 décembre), cela faisait environ
141 heures de moteur 1 seul, et l'ablation champion flux par flux
environ 18 heures. L'adaptation minimale, nommée et gelée avant tout
run : deux loupes (class et family, celles qui portent la question),
toutes les cibles, ablation champion par bloc-trait. Coût pur estimé
du design retenu : moteur 1 environ 1,8 heure, paires environ
0,1 heure, champion environ 2,9 heures, soit environ 4,9 heures hors
redémarrages.

#### 4B.2 La chronologie réelle du 8 décembre 2026

Les heures ci-dessous sont en heure de Montréal (EST, UTC−5). Le
journal `campaign.log` écrit en UTC ; il compte 1 007 lignes. La
campagne a été lancée après la publication vérifiée du bras 1, dans
l'ordre demandé par Zackary.

- **Avant 06 h 01** : protocole et provenance écrits et gelés,
  données préparées et hachées, coûts mesurés par micro-bancs, test à
  blanc fait (aucun résultat compté), publication du bras 1 vérifiée.
- **06 h 01 EST** (11 h 01 UTC) : lancement de l'étape moteur 1.
- **06 h 01 → 09 h 50 EST** : moteur 1. La machine a redémarré
  plusieurs fois ; le journal montre 14 démarrages de l'étape moteur 1
  au total, chacun reprenant aux checkpoints déjà écrits. La loupe
  class a fini la première (152 cibles), puis la loupe family.
  Aucun run partiel compté, rien perdu à chaque reprise.
- **09 h 50 EST** (14 h 50 UTC) : moteur 1 terminé, code de retour 0.
  47 424 signatures, les deux loupes à 152/152. L'étape paires
  démarre immédiatement.
- **09 h 57 EST** (14 h 57 UTC) : paires terminées, 3 040 évaluations,
  taux de changement 16,4 % au total des deux loupes. L'étape champion
  démarre.
- **09 h 57 → 16 h 12 EST** : champion, l'étape lente (25 analyses par
  checkpoint, environ 35 secondes par checkpoint). Redémarrages
  absorbés de la même façon : à chaque reprise, moteur 1 et paires
  sont sautés parce que leurs CSV existent, et le champion repart au
  checkpoint suivant. La loupe class du champion a fini avant la
  loupe family.
- **16 h 12 EST** (21 h 12 UTC) : « CAMPAGNE TERMINÉE » dans le
  journal. Comptes vérifiés sur disque : 47 424, 3 040, 7 600, total
  58 064, exactement les comptes gelés. Analyse, rapport, PDF et zip
  produits ensuite ; verdict livré le soir même.

Durée totale écoulée : environ 10 heures, pour environ 4,9 heures de
calcul pur estimé. L'écart, ce sont les redémarrages de la machine et
les attentes entre reprises. Le design à checkpoints fins — un
fichier par (loupe, cible), dès le départ — est ce qui a fait que
rien n'a été perdu : le travail terminé survit sur disque, le travail
en cours au moment d'un redémarrage n'est jamais compté et est refait
à la reprise.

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

**Exemple concret.** `season__s` (espèce présente au printemps) sous class :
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


### 6A. Les tableaux complets et quatre études de cas

La section 5 a donné les résultats un par un, la section 6 le détail
chiffré. Cette section donne les tableaux complets — pas seulement
les têtes de liste — puis quatre études de cas travaillées de bout en
bout. Tous les tableaux sont extraits de `analyse_resultats.json` et
des trois CSV de signatures ; aucun chiffre n'est estimé.

Comment lire les tableaux de pivots et de cibles sensibles. Un
**pivot** se lit par le flux retiré : « quand on retire ce flux du
contexte, le verdict change dans X % des cibles possibles ». Le
dénominateur moteur 1 est 151 (le flux retiré ne peut pas être sa
propre cible, et la loupe n'est pas une cible). Une **cible sensible**
se lit par la cible : « quand on retire des flux un par un autour de
cette cible, son verdict change dans X % des retraits ». Le
dénominateur moteur 1 est 151 retraits ; le dénominateur champion est
20 retraits de bloc. Les égalités sont fréquentes : beaucoup de flux
partagent le même nombre de changements. Les rangs sont donc des
plateaux, pas des marches nettes — un flux classé 12e à égalité avec
huit autres ne doit pas être lu comme « le 12e » au sens strict.

#### 6A.1 Pivots flux moteur 1 — top 30 par loupe

Loupe **class** (tri par comestibilité) :

| Rang | Flux retiré (pivot) | Changements | Dénominateur | Taux |
|---|---|---|---|---|
| 1 | `gill-attachment__manquant` | 16 | 151 | 10,6 % |
| 2 | `family` | 15 | 151 | 9,9 % |
| 3 | `Cap-surface__manquant` | 14 | 151 | 9,3 % |
| 4 | `ring-type__manquant` | 14 | 151 | 9,3 % |
| 5 | `Spore-print-color__manquant` | 13 | 151 | 8,6 % |
| 6 | `gill-attachment__a` | 13 | 151 | 8,6 % |
| 7 | `ring-type__z` | 13 | 151 | 8,6 % |
| 8 | `Spore-print-color__nb_modalites` | 12 | 151 | 7,9 % |
| 9 | `gill-color__b` | 12 | 151 | 7,9 % |
| 10 | `ring-type__e` | 12 | 151 | 7,9 % |
| 11 | `stem-surface__manquant` | 12 | 151 | 7,9 % |
| 12 | `Cap-surface__d` | 11 | 151 | 7,3 % |
| 13 | `Spore-print-color__u` | 11 | 151 | 7,3 % |
| 14 | `cap-shape__s` | 11 | 151 | 7,3 % |
| 15 | `gill-attachment__nb_modalites` | 11 | 151 | 7,3 % |
| 16 | `gill-color__nb_modalites` | 11 | 151 | 7,3 % |
| 17 | `gill-color__u` | 11 | 151 | 7,3 % |
| 18 | `habitat__u` | 11 | 151 | 7,3 % |
| 19 | `stem-color__p` | 11 | 151 | 7,3 % |
| 20 | `stem-height__max` | 11 | 151 | 7,3 % |
| 21 | `veil-color__manquant` | 11 | 151 | 7,3 % |
| 22 | `veil-color__u` | 11 | 151 | 7,3 % |
| 23 | `Spore-print-color__k` | 10 | 151 | 6,6 % |
| 24 | `Spore-print-color__w` | 10 | 151 | 6,6 % |
| 25 | `cap-color__p` | 10 | 151 | 6,6 % |
| 26 | `cap-diameter__max` | 10 | 151 | 6,6 % |
| 27 | `cap-shape__f` | 10 | 151 | 6,6 % |
| 28 | `does-bruise-or-bleed__f` | 10 | 151 | 6,6 % |
| 29 | `gill-attachment__d` | 10 | 151 | 6,6 % |
| 30 | `gill-attachment__x` | 10 | 151 | 6,6 % |

Loupe **family** (tri par famille) :

| Rang | Flux retiré (pivot) | Changements | Dénominateur | Taux |
|---|---|---|---|---|
| 1 | `class` | 16 | 151 | 10,6 % |
| 2 | `gill-attachment__manquant` | 13 | 151 | 8,6 % |
| 3 | `ring-type__manquant` | 13 | 151 | 8,6 % |
| 4 | `veil-color__manquant` | 13 | 151 | 8,6 % |
| 5 | `stem-surface__manquant` | 11 | 151 | 7,3 % |
| 6 | `Cap-surface__manquant` | 9 | 151 | 6,0 % |
| 7 | `gill-color__o` | 9 | 151 | 6,0 % |
| 8 | `gill-attachment__nb_modalites` | 8 | 151 | 5,3 % |
| 9 | `gill-attachment__p` | 8 | 151 | 5,3 % |
| 10 | `gill-color__nb_modalites` | 8 | 151 | 5,3 % |
| 11 | `gill-color__p` | 8 | 151 | 5,3 % |
| 12 | `gill-spacing__d` | 8 | 151 | 5,3 % |
| 13 | `habitat__w` | 8 | 151 | 5,3 % |
| 14 | `Spore-print-color__manquant` | 7 | 151 | 4,6 % |
| 15 | `gill-color__n` | 7 | 151 | 4,6 % |
| 16 | `gill-spacing__manquant` | 7 | 151 | 4,6 % |
| 17 | `stem-color__o` | 7 | 151 | 4,6 % |
| 18 | `veil-color__n` | 7 | 151 | 4,6 % |
| 19 | `cap-color__o` | 6 | 151 | 4,0 % |
| 20 | `gill-attachment__e` | 6 | 151 | 4,0 % |
| 21 | `gill-attachment__s` | 6 | 151 | 4,0 % |
| 22 | `gill-attachment__x` | 6 | 151 | 4,0 % |
| 23 | `gill-color__u` | 6 | 151 | 4,0 % |
| 24 | `gill-spacing__c` | 6 | 151 | 4,0 % |
| 25 | `gill-spacing__nb_modalites` | 6 | 151 | 4,0 % |
| 26 | `habitat__d` | 6 | 151 | 4,0 % |
| 27 | `habitat__m` | 6 | 151 | 4,0 % |
| 28 | `ring-type__l` | 6 | 151 | 4,0 % |
| 29 | `ring-type__m` | 6 | 151 | 4,0 % |
| 30 | `ring-type__r` | 6 | 151 | 4,0 % |

Lecture simple : sous les deux loupes, la tête du classement est
occupée par des indicateurs `__manquant` et par l'autre loupe
(`family` sous class, `class` sous family). Savoir pour quelles
espèces le guide ne dit rien pèse plus, dans le contexte, que la
plupart des informations écrites. Et le tri par comestibilité pèse
dans la lecture par famille, et inversement : chaque loupe est un
pivot de tête sous l'autre loupe.

#### 6A.2 Cibles les plus sensibles moteur 1 — top 20 par loupe

Loupe **class** :

| Rang | Cible sensible | Changements | Dénominateur | Taux |
|---|---|---|---|---|
| 1 | `gill-color__p` | 116 | 151 | 76,8 % |
| 2 | `stem-color__f` | 101 | 151 | 66,9 % |
| 3 | `cap-diameter__min` | 99 | 151 | 65,6 % |
| 4 | `stem-height__max` | 99 | 151 | 65,6 % |
| 5 | `stem-color__w` | 97 | 151 | 64,2 % |
| 6 | `cap-diameter__max` | 82 | 151 | 54,3 % |
| 7 | `stem-surface__t` | 78 | 151 | 51,7 % |
| 8 | `stem-surface__i` | 71 | 151 | 47,0 % |
| 9 | `stem-surface__f` | 69 | 151 | 45,7 % |
| 10 | `stem-surface__nb_modalites` | 68 | 151 | 45,0 % |
| 11 | `stem-root__f` | 59 | 151 | 39,1 % |
| 12 | `veil-color__nb_modalites` | 57 | 151 | 37,7 % |
| 13 | `veil-type__manquant` | 56 | 151 | 37,1 % |
| 14 | `veil-type__nb_modalites` | 46 | 151 | 30,5 % |
| 15 | `veil-type__u` | 36 | 151 | 23,8 % |
| 16 | `cap-shape__x` | 30 | 151 | 19,9 % |
| 17 | `cap-color__y` | 18 | 151 | 11,9 % |
| 18 | `Cap-surface__l` | 8 | 151 | 5,3 % |
| 19 | `stem-root__c` | 6 | 151 | 4,0 % |
| 20 | `Spore-print-color__r` | 3 | 151 | 2,0 % |

Loupe **family** :

| Rang | Cible sensible | Changements | Dénominateur | Taux |
|---|---|---|---|---|
| 1 | `cap-color__y` | 96 | 151 | 63,6 % |
| 2 | `gill-color__o` | 86 | 151 | 57,0 % |
| 3 | `ring-type__nb_modalites` | 56 | 151 | 37,1 % |
| 4 | `cap-color__r` | 48 | 151 | 31,8 % |
| 5 | `gill-spacing__f` | 29 | 151 | 19,2 % |
| 6 | `gill-attachment__f` | 28 | 151 | 18,5 % |
| 7 | `gill-color__f` | 27 | 151 | 17,9 % |
| 8 | `veil-color__u` | 27 | 151 | 17,9 % |
| 9 | `habitat__h` | 25 | 151 | 16,6 % |
| 10 | `stem-color__e` | 22 | 151 | 14,6 % |
| 11 | `stem-surface__t` | 20 | 151 | 13,2 % |
| 12 | `ring-type__m` | 19 | 151 | 12,6 % |
| 13 | `veil-color__manquant` | 19 | 151 | 12,6 % |
| 14 | `cap-color__u` | 18 | 151 | 11,9 % |
| 15 | `cap-shape__c` | 14 | 151 | 9,3 % |
| 16 | `ring-type__p` | 9 | 151 | 6,0 % |
| 17 | `stem-height__min` | 8 | 151 | 5,3 % |
| 18 | `stem-color__u` | 4 | 151 | 2,6 % |
| 19 | `Spore-print-color__r` | 3 | 151 | 2,0 % |
| 20 | `gill-color__u` | 3 | 151 | 2,0 % |

Lecture simple : la sensibilité est très concentrée. Sous class,
`gill-color__p` change de verdict sous 116 retraits sur 151
(76,8 %) ; à l'autre bout, 76 cibles sur 152 ne changent sous aucun
retrait. Entre les deux, la chute est rapide : après les 15 premières
cibles environ, on tombe sous les 25 %. Le taux moyen de 5,6 % ne
décrit donc presque aucune cible réelle : il mélange une minorité de
cibles instables et une moitié de cibles inertes.

#### 6A.3 Pivots bloc champion — tous les blocs, par loupe

Le champion retire des traits entiers. Il n'y a que 22 blocs, donc le
tableau est complet. Le dénominateur varie parce qu'un bloc ne peut
pas être retiré quand la cible vit dans ce bloc, ni quand le bloc est
la loupe.

Loupe **class** :

| Rang | Bloc-trait retiré (pivot) | Changements | Dénominateur | Taux |
|---|---|---|---|---|
| 1 | `stem-surface` | 27 | 142 | 19,0 % |
| 2 | `cap-color` | 26 | 139 | 18,7 % |
| 3 | `Cap-surface` | 24 | 139 | 17,3 % |
| 4 | `ring-type` | 24 | 142 | 16,9 % |
| 5 | `Spore-print-color` | 24 | 143 | 16,8 % |
| 6 | `gill-color` | 22 | 139 | 15,8 % |
| 7 | `does-bruise-or-bleed` | 23 | 149 | 15,4 % |
| 8 | `season` | 22 | 147 | 15,0 % |
| 9 | `stem-root` | 21 | 145 | 14,5 % |
| 10 | `gill-spacing` | 21 | 147 | 14,3 % |
| 11 | `has-ring` | 21 | 149 | 14,1 % |
| 12 | `stem-width` | 21 | 149 | 14,1 % |
| 13 | `cap-shape` | 20 | 144 | 13,9 % |
| 14 | `veil-color` | 20 | 144 | 13,9 % |
| 15 | `stem-color` | 19 | 138 | 13,8 % |
| 16 | `cap-diameter` | 19 | 149 | 12,8 % |
| 17 | `stem-height` | 19 | 149 | 12,8 % |
| 18 | `veil-type` | 19 | 149 | 12,8 % |
| 19 | `gill-attachment` | 16 | 143 | 11,2 % |
| 20 | `habitat` | 13 | 143 | 9,1 % |
| 21 | `family` | 11 | 151 | 7,3 % |

Loupe **family** :

| Rang | Bloc-trait retiré (pivot) | Changements | Dénominateur | Taux |
|---|---|---|---|---|
| 1 | `season` | 31 | 147 | 21,1 % |
| 2 | `veil-color` | 29 | 144 | 20,1 % |
| 3 | `ring-type` | 27 | 142 | 19,0 % |
| 4 | `gill-color` | 26 | 139 | 18,7 % |
| 5 | `gill-attachment` | 26 | 143 | 18,2 % |
| 6 | `gill-spacing` | 26 | 147 | 17,7 % |
| 7 | `Spore-print-color` | 25 | 143 | 17,5 % |
| 8 | `does-bruise-or-bleed` | 25 | 149 | 16,8 % |
| 9 | `stem-color` | 23 | 138 | 16,7 % |
| 10 | `stem-root` | 24 | 145 | 16,6 % |
| 11 | `cap-color` | 23 | 139 | 16,5 % |
| 12 | `stem-surface` | 23 | 142 | 16,2 % |
| 13 | `has-ring` | 24 | 149 | 16,1 % |
| 14 | `stem-width` | 24 | 149 | 16,1 % |
| 15 | `cap-shape` | 23 | 144 | 16,0 % |
| 16 | `stem-height` | 23 | 149 | 15,4 % |
| 17 | `cap-diameter` | 21 | 149 | 14,1 % |
| 18 | `habitat` | 20 | 143 | 14,0 % |
| 19 | `Cap-surface` | 19 | 139 | 13,7 % |
| 20 | `veil-type` | 18 | 149 | 12,1 % |
| 21 | `class` | 16 | 151 | 10,6 % |

Lecture simple : aucun bloc ne domine. Sous family, `season` est en
tête à 21,1 % (31 changements sur 147 retraits possibles), suivi de
`veil-color` à 20,1 % et `ring-type` à 19,0 % ; sous class,
`stem-surface` mène à 19,0 % et `season` est à 15,0 %. L'ordre des
blocs change selon la loupe, et l'écart entre le premier et le
huitième tient en quelques points. C'est un paysage de pivots
répartis, pas un pivot unique.

#### 6A.4 Cibles les plus sensibles champion — top 20 par loupe

Loupe **class** (dénominateur : 20 retraits de bloc) :

| Rang | Cible sensible | Changements | Dénominateur | Taux |
|---|---|---|---|---|
| 1 | `Cap-surface__d` | 19 | 20 | 95,0 % |
| 2 | `gill-attachment__p` | 19 | 20 | 95,0 % |
| 3 | `stem-color__l` | 19 | 20 | 95,0 % |
| 4 | `habitat__nb_modalites` | 18 | 20 | 90,0 % |
| 5 | `ring-type__f` | 18 | 20 | 90,0 % |
| 6 | `cap-color__o` | 17 | 20 | 85,0 % |
| 7 | `stem-color__nb_modalites` | 17 | 20 | 85,0 % |
| 8 | `veil-color__manquant` | 17 | 20 | 85,0 % |
| 9 | `Cap-surface__h` | 16 | 20 | 80,0 % |
| 10 | `gill-color__e` | 16 | 20 | 80,0 % |
| 11 | `habitat__w` | 16 | 20 | 80,0 % |
| 12 | `stem-root__r` | 16 | 20 | 80,0 % |
| 13 | `Spore-print-color__r` | 15 | 20 | 75,0 % |
| 14 | `season__s` | 13 | 20 | 65,0 % |
| 15 | `stem-surface__i` | 11 | 20 | 55,0 % |
| 16 | `gill-attachment__manquant` | 10 | 20 | 50,0 % |
| 17 | `veil-color__k` | 7 | 20 | 35,0 % |
| 18 | `cap-shape__f` | 5 | 20 | 25,0 % |
| 19 | `gill-attachment__x` | 5 | 20 | 25,0 % |
| 20 | `ring-type__g` | 5 | 20 | 25,0 % |

Loupe **family** :

| Rang | Cible sensible | Changements | Dénominateur | Taux |
|---|---|---|---|---|
| 1 | `cap-color__l` | 20 | 20 | 100,0 % |
| 2 | `gill-color__n` | 20 | 20 | 100,0 % |
| 3 | `Cap-surface__manquant` | 19 | 20 | 95,0 % |
| 4 | `ring-type__f` | 19 | 20 | 95,0 % |
| 5 | `cap-color__g` | 18 | 20 | 90,0 % |
| 6 | `habitat__nb_modalites` | 18 | 20 | 90,0 % |
| 7 | `stem-color__k` | 18 | 20 | 90,0 % |
| 8 | `Cap-surface__h` | 17 | 20 | 85,0 % |
| 9 | `stem-height__largeur` | 17 | 20 | 85,0 % |
| 10 | `cap-shape__x` | 16 | 20 | 80,0 % |
| 11 | `ring-type__m` | 16 | 20 | 80,0 % |
| 12 | `stem-root__r` | 16 | 20 | 80,0 % |
| 13 | `habitat__w` | 14 | 20 | 70,0 % |
| 14 | `stem-color__u` | 14 | 20 | 70,0 % |
| 15 | `veil-type__nb_modalites` | 14 | 20 | 70,0 % |
| 16 | `stem-surface__i` | 11 | 20 | 55,0 % |
| 17 | `gill-spacing__d` | 9 | 20 | 45,0 % |
| 18 | `gill-color__b` | 7 | 20 | 35,0 % |
| 19 | `has-ring__f` | 6 | 20 | 30,0 % |
| 20 | `season__s` | 6 | 20 | 30,0 % |

Lecture simple : côté champion, les cibles les plus sensibles sont
celles qui ont un verdict non nul en FULL et le perdent dès qu'on
retire presque n'importe quel trait — par exemple `Cap-surface__d`,
`gill-attachment__p` et `stem-color__l` sous class, qui changent sous
19 retraits de bloc sur 20 (95 %). À l'inverse de la concentration
moteur 1, l'instabilité champion est répartie : 101 cibles sur 152
sous class et 109 sur 152 sous family changent sous au moins un
retrait de bloc.

#### 6A.5 Tous les verdicts FULL non nuls, nommés, avec leurs chiffres

Moteur 1, loupe **class** — 8 cibles non nulles sur 152, avec les z
des quatre piliers (le pilier qui parle est celui dont le z dépasse
2) :

| Cible | Verdict moteur 1 FULL | z_sat (Higuchi) | z_crit (entropie) | z_div (Levina–Bickel) | z_null (pente spectrale) |
|---|---|---|---|---|---|
| `cap-color__y` | DIVERGENT | -1,40 | 0,19 | 3,02 | -0,23 |
| `cap-diameter__min` | SATURATED | 2,03 | -0,62 | 1,58 | 3,06 |
| `cap-shape__x` | DIVERGENT | -1,09 | 0,65 | 2,14 | 0,05 |
| `gill-color__p` | SATURATED | 2,43 | 0,83 | -0,55 | 0,39 |
| `stem-color__f` | SATURATED | 2,66 | 0,52 | 1,90 | -0,20 |
| `stem-height__max` | DIVERGENT | -0,89 | -0,60 | 2,03 | 0,16 |
| `stem-root__f` | TENSION_SPLIT | 2,60 | 0,46 | 2,17 | -0,37 |
| `stem-surface__f` | TENSION_SPLIT | 2,72 | 0,63 | 2,42 | -0,39 |

Moteur 1, loupe **family** — 11 cibles non nulles sur 152 :

| Cible | Verdict moteur 1 FULL | z_sat (Higuchi) | z_crit (entropie) | z_div (Levina–Bickel) | z_null (pente spectrale) |
|---|---|---|---|---|---|
| `cap-color__r` | DIVERGENT | 0,47 | 1,00 | 2,27 | 2,18 |
| `cap-shape__c` | DIVERGENT | -1,63 | -0,84 | 2,70 | -0,32 |
| `gill-attachment__f` | DIVERGENT | 0,36 | 1,21 | 2,67 | -1,96 |
| `gill-color__f` | DIVERGENT | 0,27 | 1,04 | 2,34 | -2,16 |
| `gill-spacing__f` | DIVERGENT | 0,36 | 1,21 | 2,67 | -1,96 |
| `habitat__h` | DIVERGENT | 1,45 | 1,14 | 2,48 | 1,46 |
| `ring-type__m` | SATURATED | 2,03 | -1,22 | -1,16 | 1,04 |
| `ring-type__nb_modalites` | SATURATED | 2,22 | -0,75 | -1,17 | 0,68 |
| `stem-height__min` | DIVERGENT | 0,88 | 1,33 | 2,48 | 0,09 |
| `stem-surface__t` | DIVERGENT | -0,60 | 1,08 | 2,34 | 0,86 |
| `veil-color__u` | DIVERGENT | 1,07 | 0,14 | 2,29 | 0,67 |

Champion, loupe **class** — toutes les cibles dont le verdict FULL
est non nul ou indéterminé, plus celles dont le p passe la barre dans
au moins une variante, avec les p des deux variantes et les pilotes :

| Cible | Verdict champion FULL | p katz27 | p agents28 | Pilote katz27 | Pilote agents28 |
|---|---|---|---|---|---|
| `Cap-surface__d` | NONLINEAR_STRUCTURE | 0.0294117647058823 | 0.0588235294117647 | PersistentHomology | PersistentHomology |
| `Cap-surface__h` | DIM_ANOMALY_VS_SURROGATE | 0.2058823529411764 | 0.2058823529411764 | MFA | MFA |
| `Spore-print-color__n` | LINEAR_OR_STOCHASTIC_NULL | 0.0294117647058823 | 0.0294117647058823 | Danco | Danco |
| `Spore-print-color__r` | DIM_ANOMALY_VS_SURROGATE | 0.5588235294117647 | 0.5588235294117647 | LevinaBickel | LevinaBickel |
| `cap-color__o` | NONLINEAR_STRUCTURE | 0.0588235294117647 | 0.088235294117647 | PermutationEntropy | PermutationEntropy |
| `cap-diameter__max` | LINEAR_OR_STOCHASTIC_NULL | 0.0294117647058823 | 0.0294117647058823 | Autocorr1 | Autocorr1 |
| `cap-shape__o` | LINEAR_OR_STOCHASTIC_NULL | 0.3529411764705882 | 0.0294117647058823 | Autocorr1 | Katz |
| `does-bruise-or-bleed__nb_modalites` | INSUFFICIENT_VALID_SURROGATES |  |  |  |  |
| `gill-attachment__p` | DIM_ANOMALY_VS_SURROGATE | 0.2647058823529412 | 0.3529411764705882 | Autocorr1 | Autocorr1 |
| `gill-color__e` | DIM_ANOMALY_VS_SURROGATE | 0.4705882352941176 | 0.5 | KolmogorovLZ | KolmogorovLZ |
| `habitat__nb_modalites` | NONLINEAR_STRUCTURE | 0.7058823529411765 | 0.7058823529411765 | PermutationEntropy | PermutationEntropy |
| `habitat__w` | DIM_ANOMALY_VS_SURROGATE | 0.1176470588235294 | 0.1176470588235294 | Danco | Danco |
| `has-ring__nb_modalites` | INSUFFICIENT_VALID_SURROGATES |  |  |  |  |
| `ring-type__e` | LINEAR_OR_STOCHASTIC_NULL | 0.0294117647058823 | 0.0294117647058823 | Danco | Danco |
| `ring-type__f` | NONLINEAR_STRUCTURE | 0.1176470588235294 | 0.1470588235294117 | PermutationEntropy | PermutationEntropy |
| `ring-type__g` | LINEAR_OR_STOCHASTIC_NULL | 0.0294117647058823 | 0.0294117647058823 | PCA_Participation | PCA_Participation |
| `season__s` | NONLINEAR_STRUCTURE | 0.0294117647058823 | 0.0588235294117647 | PermutationEntropy | PermutationEntropy |
| `stem-color__l` | NONLINEAR_STRUCTURE | 0.1176470588235294 | 0.1176470588235294 | PermutationEntropy | PermutationEntropy |
| `stem-color__nb_modalites` | NONLINEAR_STRUCTURE | 0.2352941176470588 | 0.2941176470588235 | Higuchi | Higuchi |
| `stem-color__o` | LINEAR_OR_STOCHASTIC_NULL | 0.0294117647058823 | 0.0294117647058823 | Danco | Danco |
| `stem-root__r` | NONLINEAR_STRUCTURE | 0.0294117647058823 | 0.0294117647058823 | PermutationEntropy | PermutationEntropy |
| `stem-surface__i` | DIM_ANOMALY_VS_SURROGATE | 0.3823529411764705 | 0.4117647058823529 | GrassbergerProcaccia | GrassbergerProcaccia |
| `veil-color__manquant` | DIM_ANOMALY_VS_SURROGATE | 0.2941176470588235 | 0.2941176470588235 | Higuchi | Higuchi |
| `veil-type__manquant` | LINEAR_OR_STOCHASTIC_NULL | 0.0294117647058823 | 0.0294117647058823 | PCA_Participation | PCA_Participation |

Champion, loupe **family** — même tableau :

| Cible | Verdict champion FULL | p katz27 | p agents28 | Pilote katz27 | Pilote agents28 |
|---|---|---|---|---|---|
| `Cap-surface__h` | DIM_ANOMALY_VS_SURROGATE | 0.5588235294117647 | 0.5882352941176471 | LevinaBickel | LevinaBickel |
| `Cap-surface__manquant` | NONLINEAR_STRUCTURE | 0.2352941176470588 | 0.2352941176470588 | PermutationEntropy | PermutationEntropy |
| `cap-color__g` | NONLINEAR_STRUCTURE | 0.7352941176470589 | 0.7352941176470589 | PermutationEntropy | PermutationEntropy |
| `cap-color__l` | DIM_ANOMALY_VS_SURROGATE | 0.6764705882352942 | 0.7352941176470589 | PermutationEntropy | PermutationEntropy |
| `cap-shape__x` | DIM_ANOMALY_VS_SURROGATE | 0.5882352941176471 | 0.6176470588235294 | LevinaBickel | LevinaBickel |
| `does-bruise-or-bleed__nb_modalites` | INSUFFICIENT_VALID_SURROGATES |  |  |  |  |
| `gill-attachment__a` | LINEAR_OR_STOCHASTIC_NULL | 0.0294117647058823 | 0.0588235294117647 | CorrelationD2 | CorrelationD2 |
| `gill-color__n` | DIM_ANOMALY_VS_SURROGATE | 0.3529411764705882 | 0.3529411764705882 | LevinaBickel | LevinaBickel |
| `habitat__nb_modalites` | DIM_ANOMALY_VS_SURROGATE | 0.088235294117647 | 0.088235294117647 | Sevcik | Sevcik |
| `habitat__w` | DIM_ANOMALY_VS_SURROGATE | 0.2941176470588235 | 0.2941176470588235 | Danco | Danco |
| `has-ring__nb_modalites` | INSUFFICIENT_VALID_SURROGATES |  |  |  |  |
| `ring-type__f` | NONLINEAR_STRUCTURE | 0.0294117647058823 | 0.0588235294117647 | PermutationEntropy | PermutationEntropy |
| `ring-type__g` | LINEAR_OR_STOCHASTIC_NULL | 0.0294117647058823 | 0.0294117647058823 | PCA_Participation | PCA_Participation |
| `ring-type__m` | NONLINEAR_STRUCTURE | 0.1470588235294117 | 0.1470588235294117 | PermutationEntropy | PermutationEntropy |
| `stem-color__k` | NONLINEAR_STRUCTURE | 0.7352941176470589 | 0.7352941176470589 | PermutationEntropy | PermutationEntropy |
| `stem-color__u` | DIM_ANOMALY_VS_SURROGATE | 0.3529411764705882 | 0.3823529411764705 | LevinaBickel | LevinaBickel |
| `stem-height__largeur` | NONLINEAR_STRUCTURE | 0.08823529411764706 | 0.08823529411764706 | PermutationEntropy | PermutationEntropy |
| `stem-root__r` | NONLINEAR_STRUCTURE | 0.0294117647058823 | 0.0294117647058823 | PermutationEntropy | PermutationEntropy |
| `veil-type__nb_modalites` | DIM_ANOMALY_VS_SURROGATE | 0.2941176470588235 | 0.2941176470588235 | PCA_Participation | PCA_Participation |

Lecture simple : les listes sont courtes. En contexte complet, les
deux moteurs disent « rien de particulier » sur la grande majorité
des cibles, et les exceptions se comptent et se nomment. Les p
significatifs sont tous exactement 0,0294 = 1/34, le plancher de la
grille : on ne peut pas les classer entre eux par force.

#### 6A.6 Transitions complètes — dans quel sens les verdicts basculent

Moteur 1, ablation d'un flux, loupe **class** (1 281 changements) :

| Transition de verdict quand on retire | Cas | Part des changements |
|---|---|---|
| NULL_CONTRADICTED -> SATURATED | 477 | 37,2 % |
| NULL_CONTRADICTED -> DIVERGENT | 209 | 16,3 % |
| SATURATED -> NULL_CONTRADICTED | 187 | 14,6 % |
| DIVERGENT -> NULL_CONTRADICTED | 147 | 11,5 % |
| TENSION_SPLIT -> SATURATED | 104 | 8,1 % |
| SATURATED -> TENSION_SPLIT | 104 | 8,1 % |
| SATURATED -> DIVERGENT | 25 | 2,0 % |
| TENSION_SPLIT -> NULL_CONTRADICTED | 24 | 1,9 % |
| NULL_CONTRADICTED -> TENSION_SPLIT | 4 | 0,3 % |
| **Total des changements** | **1281** | **100 %** |

Moteur 1, ablation d'un flux, loupe **family** (632 changements) :

| Transition de verdict quand on retire | Cas | Part des changements |
|---|---|---|
| NULL_CONTRADICTED -> DIVERGENT | 285 | 45,1 % |
| DIVERGENT -> NULL_CONTRADICTED | 226 | 35,8 % |
| SATURATED -> NULL_CONTRADICTED | 75 | 11,9 % |
| NULL_CONTRADICTED -> SATURATED | 45 | 7,1 % |
| NULL_CONTRADICTED -> CRITICAL | 1 | 0,2 % |
| **Total des changements** | **632** | **100 %** |

Champion, ablation d'un bloc-trait, loupe **class** (432
changements) :

| Transition de verdict quand on retire | Cas | Part des changements |
|---|---|---|
| NONLINEAR_STRUCTURE -> LINEAR_OR_STOCHASTIC_NULL | 131 | 30,3 % |
| LINEAR_OR_STOCHASTIC_NULL -> DIM_ANOMALY_VS_SURROGATE | 130 | 30,1 % |
| DIM_ANOMALY_VS_SURROGATE -> LINEAR_OR_STOCHASTIC_NULL | 108 | 25,0 % |
| LINEAR_OR_STOCHASTIC_NULL -> NONLINEAR_STRUCTURE | 55 | 12,7 % |
| NONLINEAR_STRUCTURE -> DIM_ANOMALY_VS_SURROGATE | 6 | 1,4 % |
| DIM_ANOMALY_VS_SURROGATE -> NONLINEAR_STRUCTURE | 2 | 0,5 % |
| **Total des changements** | **432** | **100 %** |

Champion, ablation d'un bloc-trait, loupe **family** (496
changements) :

| Transition de verdict quand on retire | Cas | Part des changements |
|---|---|---|
| LINEAR_OR_STOCHASTIC_NULL -> DIM_ANOMALY_VS_SURROGATE | 166 | 33,5 % |
| DIM_ANOMALY_VS_SURROGATE -> LINEAR_OR_STOCHASTIC_NULL | 127 | 25,6 % |
| NONLINEAR_STRUCTURE -> LINEAR_OR_STOCHASTIC_NULL | 120 | 24,2 % |
| LINEAR_OR_STOCHASTIC_NULL -> NONLINEAR_STRUCTURE | 74 | 14,9 % |
| DIM_ANOMALY_VS_SURROGATE -> NONLINEAR_STRUCTURE | 6 | 1,2 % |
| NONLINEAR_STRUCTURE -> DIM_ANOMALY_VS_SURROGATE | 3 | 0,6 % |
| **Total des changements** | **496** | **100 %** |

Lecture simple : partout, les bascules vont dans les deux sens.
Retirer une pièce fait apparaître une structure presque aussi souvent
qu'elle en fait disparaître une. Il n'y a pas de sens privilégié, et
c'est un fait de la mesure, pas un défaut : le verdict décrit une
forme relative au contexte, et changer le contexte peut la faire
apparaître ou disparaître.

#### 6A.7 Pilotes du MaxT — tous les agents, par loupe

Le pilote est l'agent qui fournit le maximum du test global, donc qui
décide du p. Le tableau donne, pour chaque agent, combien de fois il
a piloté sur les 3 800 signatures champion de la loupe, dans chaque
variante. Les 50 signatures sans p valide (les contextes des 2 cibles
sans substitut valide) apparaissent comme « aucun pilote ».
SpectralBeta n'apparaît pas : exclu du MaxT dans les deux variantes
(non calibrable sous IAAFT). FisherDimension, Skewness et Kurtosis
n'apparaissent pas non plus : invariants sous IAAFT à amplitude
exacte, leur écart est nul par construction, ils ne pilotent jamais.
Katz apparaît en agents28 et disparaît en katz27, par construction de
la variante principale.

Loupe **class** :

| Agent pilote du MaxT | Fois pilote en agents28 | Fois pilote en katz27 |
|---|---|---|
| Danco | 483 | 486 |
| PCA_Participation | 276 | 280 |
| BoxCounting | 232 | 234 |
| PermutationEntropy | 214 | 217 |
| PersistentHomology | 210 | 219 |
| Higuchi | 180 | 180 |
| DFA | 173 | 175 |
| CorrelationD2 | 163 | 165 |
| LevinaBickel | 157 | 158 |
| GrassbergerProcaccia | 134 | 137 |
| Hurst | 125 | 126 |
| GraphCluster | 115 | 122 |
| Autocorr1 | 111 | 152 |
| SampleEn | 108 | 110 |
| LocalPCA | 107 | 109 |
| TwoNN | 105 | 107 |
| InformationD1 | 103 | 108 |
| LyapunovRosenstein | 103 | 104 |
| Sevcik | 103 | 106 |
| VisibilityGraph | 102 | 103 |
| MFA | 100 | 100 |
| MFDFASpectrum | 95 | 95 |
| Katz | 94 | 0 |
| Petrosian | 91 | 91 |
| KolmogorovLZ | 66 | 66 |
| (aucun — 50 signatures sans p valide) | 50 | 50 |

Loupe **family** :

| Agent pilote du MaxT | Fois pilote en agents28 | Fois pilote en katz27 |
|---|---|---|
| Danco | 479 | 482 |
| PCA_Participation | 277 | 289 |
| PermutationEntropy | 255 | 259 |
| Higuchi | 195 | 196 |
| PersistentHomology | 195 | 209 |
| BoxCounting | 192 | 195 |
| CorrelationD2 | 173 | 178 |
| LevinaBickel | 160 | 168 |
| DFA | 153 | 157 |
| Hurst | 144 | 147 |
| Autocorr1 | 131 | 172 |
| SampleEn | 126 | 127 |
| Katz | 122 | 0 |
| InformationD1 | 120 | 128 |
| GrassbergerProcaccia | 118 | 121 |
| TwoNN | 116 | 117 |
| Sevcik | 110 | 113 |
| GraphCluster | 107 | 108 |
| Petrosian | 101 | 102 |
| MFA | 100 | 102 |
| LyapunovRosenstein | 94 | 96 |
| VisibilityGraph | 84 | 85 |
| LocalPCA | 81 | 81 |
| MFDFASpectrum | 60 | 61 |
| KolmogorovLZ | 57 | 57 |
| (aucun — 50 signatures sans p valide) | 50 | 50 |

Lecture simple : le pilotage est diffus. Danco pilote le plus souvent
(environ 480 fois par loupe), suivi de PCA_Participation (environ
280), puis une longue queue d'agents entre 60 et 260 pilotages. Aucun
agent ne décide seul de la campagne. Katz, à 94 et 122 pilotages, est
dans la queue, loin derrière les pilotes habituels — comme au bras 1,
et contrairement aux systèmes du 6 décembre où il pilotait 11,7 % des
signatures.

#### 6A.8 Concordance détaillée — les désaccords, nommés un par un

Sous class : 127 accords (127 doubles nuls, 0 double structure), 23
désaccords, 2 indéterminées. Les 23 désaccords, nommés :

| Cible | Moteur 1 FULL | Champion FULL | Sens du désaccord |
|---|---|---|---|
| `Cap-surface__d` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `Cap-surface__h` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `Spore-print-color__r` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `cap-color__o` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `cap-color__y` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `cap-diameter__min` | SATURATED | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `cap-shape__x` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `gill-attachment__p` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `gill-color__e` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `gill-color__p` | SATURATED | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `habitat__nb_modalites` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `habitat__w` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `ring-type__f` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `season__s` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `stem-color__f` | SATURATED | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `stem-color__l` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `stem-color__nb_modalites` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `stem-height__max` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `stem-root__f` | TENSION_SPLIT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `stem-root__r` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `stem-surface__f` | TENSION_SPLIT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `stem-surface__i` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `veil-color__manquant` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |

Sous family : 126 accords (125 doubles nuls, 1 double structure,
`ring-type__m`), 24 désaccords, 2 indéterminées. Les 24 désaccords,
nommés :

| Cible | Moteur 1 FULL | Champion FULL | Sens du désaccord |
|---|---|---|---|
| `Cap-surface__h` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `Cap-surface__manquant` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `cap-color__g` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `cap-color__l` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `cap-color__r` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `cap-shape__c` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `cap-shape__x` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `gill-attachment__f` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `gill-color__f` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `gill-color__n` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `gill-spacing__f` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `habitat__h` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `habitat__nb_modalites` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `habitat__w` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `ring-type__f` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `ring-type__nb_modalites` | SATURATED | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `stem-color__k` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `stem-color__u` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |
| `stem-height__largeur` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `stem-height__min` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `stem-root__r` | NULL_CONTRADICTED | NONLINEAR_STRUCTURE | champion voit, moteur 1 absorbe |
| `stem-surface__t` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `veil-color__u` | DIVERGENT | LINEAR_OR_STOCHASTIC_NULL | moteur 1 voit, champion absorbe |
| `veil-type__nb_modalites` | NULL_CONTRADICTED | DIM_ANOMALY_VS_SURROGATE | champion voit, moteur 1 absorbe |

Lecture simple : les désaccords vont dans les deux sens et ne se
concentrent pas sur un trait. Quand le moteur 1 voit une structure,
le champion l'absorbe ; quand le champion voit une structure, le
moteur 1 l'absorbe. La seule cible où les deux voient une structure
en même temps, sur 304 lectures, est `ring-type__m` sous family
(SATURATED côté moteur 1, NONLINEAR_STRUCTURE côté champion). Un
accord sur le vide n'est pas une confirmation ; c'est pour cela que
le taux de concordance de 84–85 % doit toujours être lu avec sa
composition.

#### 6A.9 Paires en détail — interactions, exemples, cibles

Rappel : pour chaque cible, les 5 pivots les plus forts donnent 10
paires ; 304 paires (loupe, cible) × 10 = 3 040 paires. Chaque paire
est classée en comparant trois verdicts : le verdict FULL, les deux
verdicts après retrait simple de chaque flux, et le verdict après
retrait des deux ensemble. Invariant : retirer la paire ne change
rien. Annulation : retirer la paire restaure le verdict FULL alors
qu'un retrait simple le changeait. Flip partagé : retirer la paire
change le verdict, et au moins un retrait simple le changeait déjà.
Synergie pure : retirer la paire change le verdict alors qu'aucun
retrait simple ne le changeait.

| Loupe | Invariant | Annulation | Flip partagé | Synergie pure | Total | Verdict changé |
|---|---|---|---|---|---|---|
| class | 1 002 | 274 (18,0 %) | 221 (14,5 %) | 23 (1,5 %) | 1 520 | 244 (16,1 %) |
| family | 1 036 | 229 (15,1 %) | 233 (15,3 %) | 22 (1,4 %) | 1 520 | 255 (16,8 %) |
| Deux loupes nommées | 2 038 | 503 | 454 | 45 | 3 040 | 499 (16,4 %) |

Exemples réels, tirés des fichiers. Annulation : cible
`Cap-surface__t` sous class, verdict FULL `NULL_CONTRADICTED` ;
retirer `gill-attachment__manquant` seul change le verdict, mais
retirer `gill-attachment__manquant` et `Cap-surface__y` ensemble le
restaure. Synergie pure : cible `Cap-surface__h` sous class, verdict
FULL `NULL_CONTRADICTED` ; retirer `Cap-surface__i` seul ne change
rien, retirer `Cap-surface__d` seul ne change rien, mais retirer les
deux ensemble donne `DIVERGENT`. Flip partagé : cible `cap-shape__x`
sous class, verdict FULL `DIVERGENT` ; retirer `cap-shape__s` seul
fait déjà tomber le verdict, et retirer `cap-shape__s` avec
`cap-shape__p` le fait tomber aussi.

Les cibles dont les 10 paires changent toutes le verdict existent des
deux côtés : sous class, `cap-shape__x`, `gill-color__p`,
`stem-root__f` et `stem-surface__f` changent sous leurs 10 paires ;
sous family, `cap-shape__c`, `cap-color__r`, `stem-surface__t`,
`veil-color__u`, `ring-type__nb_modalites` et `stem-height__min`
aussi. Ce sont les cibles déjà sensibles à l'ordre 1 : la paire ne
fait qu'amplifier ce que le retrait simple montrait. Le profil
d'ensemble reste celui du bras 1 : l'annulation domine la synergie
pure dans un rapport d'environ 11 contre 1. Le contexte compense plus
qu'il ne révèle.

---

#### 6A.10 Étude de cas 1 — `season`, le pivot de tête sous family

**La cible et le trait.** `season` est le trait « saison de présence »
du guide. Il produit 5 flux : `season__s` (printemps, 23 espèces),
`season__u` (été, 140 espèces), `season__a` (automne, 168 espèces),
`season__w` (hiver, 41 espèces) et `season__nb_modalites`. La plupart
des espèces sont présentes en automne ; le printemps est la saison
rare dans ce guide. Comme bloc-trait côté champion, retirer `season`
enlève ces 5 flux du contexte d'un coup.

**Comme pivot.** Sous la loupe family, retirer le bloc `season`
change le verdict champion de 31 cibles sur 147 retraits possibles,
soit 21,1 % : c'est le pivot bloc de tête sous family, devant
`veil-color` (20,1 %). Les 31 cibles dont le verdict bascule quand on
retire la saison sous family sont nommées dans les résultats :
`cap-shape__x`, `cap-shape__f`, `cap-shape__o`, `Cap-surface__g`,
`Cap-surface__h`, `Cap-surface__t`, `Cap-surface__y`,
`Cap-surface__k`, `Cap-surface__manquant`, `cap-color__e`,
`cap-color__g`, `cap-color__w`, `cap-color__l`, `gill-attachment__s`,
`gill-color__n`, `stem-root__r`, `stem-surface__i`,
`stem-surface__h`, `stem-color__b`, `stem-color__k`,
`veil-type__nb_modalites`, `veil-color__manquant`, `has-ring__t`,
`has-ring__f`, `ring-type__f`, `ring-type__m`, `habitat__h`,
`habitat__w`, `habitat__nb_modalites`, `stem-height__largeur` et
`stem-width__largeur`. Sous la loupe class, le même retrait change
22 verdicts sur 147 (15,0 %) : visible, pas en tête. Côté moteur 1,
les flux de saison comme pivots individuels sont au milieu du
classement sous class (`season__s` 6,6 %, rang 34 sur 153 ;
`season__u` et `season__a` 4,6 % ; `season__w` 4,0 %).

**Comme cible.** `season__s` (présent au printemps, 23 espèces) sous
class : verdict moteur 1 FULL `NULL_CONTRADICTED`, insensible à
chaque retrait simple (0 changement sur 151) ; mais côté champion,
verdict FULL `NONLINEAR_STRUCTURE`, p = 0,0294 en katz27
(significatif, au plancher de la grille), p = 0,0588 en agents28 (pas
significatif), pilote PermutationEntropy dans les deux variantes.
Retirer 13 blocs-traits sur 20 fait tomber ce verdict champion ; les
ajouts peu communs le font aussi presque tous tomber, avec des p qui
remontent à 0,44–0,74. Sous family, la même cible est nulle des deux
côtés (champion p = 0,1470 dans les deux variantes).

**Lecture prudente.** La saison est le plus fort des quatre traits
quasi mesurés, et le seul à être pivot de tête quelque part. Mais
c'est un pivot de tête sous une loupe, côté champion, au grain bloc,
avec un écart de quelques points sur les suivants ; et sa cible
significative l'est au premier pas de la grille, dans une variante
sur deux, sous une loupe sur deux. Visible, pas dominante : c'est
exactement la réponse gelée de la section 5.6, vue de près.

#### 6A.11 Étude de cas 2 — `gill-attachment__manquant`, le pivot des trous du guide

**La cible et le flux.** `gill-attachment` est l'attache des lamelles
au pied. Le guide ne la renseigne pas pour 28 espèces sur 173
(16,2 %). Le flux `gill-attachment__manquant` vaut 1 pour ces
28 espèces, 0 pour les 145 autres. Il ne décrit aucune propriété du
champignon ; il décrit un trou dans la fiche.

**Comme pivot.** Sous la loupe class, c'est le pivot flux de tête du
moteur 1 : retirer ce seul flux du contexte change le verdict de
16 cibles sur 151 (10,6 %). Les 16 cibles qui basculent sont nommées :
`cap-shape__x`, `Cap-surface__t`, `cap-color__y`,
`gill-attachment__a`, `stem-surface__i`, `stem-surface__f`,
`stem-surface__nb_modalites`, `stem-color__l`, `stem-color__k`,
`stem-color__f`, `veil-color__y`, `veil-color__u`, `season__w`,
`cap-diameter__min`, `cap-diameter__max` et `stem-height__max`. Sous
family, il reste dans la tête : 13 changements sur 151 (8,6 %), à
égalité avec deux autres indicateurs de manquant. Les autres
indicateurs `__manquant` occupent le même haut de classement sous les
deux loupes (tableaux 6A.1).

**Comme cible.** En contexte FULL, `gill-attachment__manquant` est
nul des deux côtés : moteur 1 `NULL_CONTRADICTED` sous les deux
loupes, insensible à chaque retrait simple côté moteur 1
(0 changement sur 151) ; champion `LINEAR_OR_STOCHASTIC_NULL`,
p = 0,0882 en katz27 sous class et 0,4411 sous family, pilote
CorrelationD2. Côté champion, retirer 10 blocs sur 20 sous class
change son verdict — le bloc `family` lui-même en fait partie — et
certains ajouts peu communs le rendent significatif au plancher
(p = 0,0294) tout en gardant un verdict nul ou en le faisant basculer
en `DIM_ANOMALY_VS_SURROGATE` selon l'ajout.

**Lecture prudente.** Le flux le plus pivot du système côté moteur 1
est un indicateur de trou, et comme cible il ne montre rien de
stable. C'est le motif central de ce bras, vu de près : ce qui pèse
le plus dans le contexte, c'est la structure des absences du guide.
Le lire comme un effet de l'attache des lamelles serait une erreur ;
le lire comme « les fiches incomplètes ne sont pas incomplètes au
hasard, et l'instrument le voit » est la lecture descriptive correcte.

#### 6A.12 Étude de cas 3 — `ring-type__g`, significatif sous les deux loupes

**La cible et le flux.** `ring-type` est le type d'anneau sur le pied.
La modalité g signifie « rainuré » (grooved) dans les métadonnées.
Seules 5 espèces sur 173 portent cette modalité dans leur ensemble du
guide. C'est donc un flux rare : 5 fois la valeur 1, 168 fois la
valeur 0.

**En contexte FULL.** Côté moteur 1, `ring-type__g` est
`NULL_CONTRADICTED` sous les deux loupes, et presque insensible aux
retraits simples (0 changement sur 151 sous class, 1 sous family).
Côté champion, son verdict FULL est `LINEAR_OR_STOCHASTIC_NULL` sous
les deux loupes — mais son p vaut exactement 0,0294, le plancher de
la grille, dans les deux variantes et sous les deux loupes, avec
PCA_Participation comme pilote partout. C'est une des 4 cibles
significatives en katz27 sous family et une des 9 sous class ; avec
`stem-root__r`, c'est une des deux seules cibles significatives sous
les deux loupes à la fois. Retirer des blocs fait peu bouger son
verdict champion (5 retraits sur 20 sous class, 1 sur 20 sous
family : le bloc `has-ring`, ce qui est cohérent, l'anneau et son
type vivent ensemble). Les ajouts peu communs font parfois basculer
son verdict en `DIM_ANOMALY_VS_SURROGATE` tout en gardant un p au
plancher.

**Lecture prudente.** Voici le cas le plus « propre » du bras :
significatif partout, pilote stable, verdict nul. Et pourtant, la
lecture doit rester prudente, pour trois raisons nommées. Un, le p
est au plancher de la grille : 1 sur 34, on ne sait pas s'il serait
plus petit avec plus de substituts. Deux, le flux est rare
(5 espèces) : une structure portée par 5 points sur 173 est fragile
par construction. Trois, n = 173 est sous le plancher calibré :
descriptif seulement. Ce cas dit où l'instrument se distingue de ses
substituts sur ce système ; il ne dit pas que l'anneau rainuré est une
découverte.

#### 6A.13 Étude de cas 4 — `cap-diameter__max`, la taille qui parle différemment selon le moteur

**La cible et le flux.** `cap-diameter__max` est le diamètre maximal
du chapeau écrit dans le guide, en centimètres. Sur les 173 espèces,
il va de 1 à 50 cm. C'est un des flux quasi mesurés dont la question
gelée demandait s'ils changent la lecture.

**En contexte FULL.** Côté moteur 1 sous class : verdict
`NULL_CONTRADICTED`, mais cible très sensible — 82 retraits simples
sur 151 (54,3 %) changent son verdict, ce qui la place dans les
cibles les plus sensibles du bras. Les ajouts peu communs un par un
la font basculer en `SATURATED` ; l'ajout des trois ensemble la
ramène au nul. Sous family, la même cible est inerte côté moteur 1
(0 changement sur 151). Côté champion sous class : verdict
`LINEAR_OR_STOCHASTIC_NULL`, p = 0,0294 dans les deux variantes
(significatif au plancher), pilote Autocorr1, et aucun retrait de bloc
ne change son verdict (0 sur 20). Sous family : p = 0,5882, rien.
Comme pivot flux moteur 1 sous class, `cap-diameter__max` change
10 verdicts sur 151 (6,6 %, rang 26 sur 153) ; comme bloc champion,
`cap-diameter` est à 12,8 % sous class et 14,1 % sous family, sous
les pivots de tête.

**Lecture prudente.** Cette cible montre, à elle seule, pourquoi les
deux moteurs et les deux loupes doivent être rapportés séparément.
Sous class, le moteur 1 la voit instable mais nulle en FULL, le
champion la voit stable mais significative au plancher ; sous family,
les deux la voient calme. Aucune de ces quatre lectures n'écrase les
autres. Et la taille reste un intervalle écrit dans un guide, pas une
mesure sur un spécimen : « visible, pas dominante » tient ici aussi.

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


### 8A. Les campagnes précédentes, racontées — pour comprendre les comparaisons sans les avoir lues

Les comparaisons de la section 8 supposent trois terrains. Voici
chacun raconté assez pour que le tableau se comprenne seul. Les
chiffres cités sont ceux des rapports de ces campagnes ; ils ne sont
pas recalculés ici.

#### 8A.1 Le 6 décembre 2026 : la grammaire de tension sur 12 systèmes

Le 6 décembre, la même question — à quel point la conclusion sur un
trait dépend-elle du contexte qui l'entoure ? — a été posée sur
12 systèmes très différents : l'Ising classique et l'Ising quantique
(deux modèles de physique), et des données cancer (WDBC, GBSG et ses
strates cliniques, NCI-60), explicitement pas le cancer du pancréas.
17 144 évaluations moteur 1 et 780 signatures champion, toutes les
rotations contrôle × cible, ablation flux par flux, paires et
triplets, ajout des flux peu communs. Champion katz27 en primaire,
agents28 en témoin, comme ici.

Ce qui en est sorti, et qui sert de repère ici : ablation moteur 1 de
10,1 % à l'ordre 1, 15,2 % pour les paires neutres, 30,4 % pour des
triplets sélectionnés — la contextualité monte avec la dose de
contexte retiré. Ablation champion 8,0 %. Ajout des peu communs
13,8 %, contre retrait 10,1 % : l'asymétrie ajout/retrait apparaît là
pour la première fois. Katz pilote le MaxT agents28 dans 11,7 % des
signatures (91 sur 780), et les significatifs passent de 106 en
agents28 à 97 en katz27 (12 perdus, 3 gagnés) : sur ces systèmes,
l'exclusion de Katz retire de l'inflation, comme la calibration
l'avait prévu. Concordance des moteurs 86,9 % en général, mais 0 %
sur l'Ising quantique, où les deux moteurs s'inversent complètement
(champion NONLINEAR_STRUCTURE 7 fois sur 7, moteur 1 nul à 91 %) :
l'hypothèse nommée alors, non démontrée, est « deux nuls, deux
questions » sur des courbes lisses déterministes. C'est aussi de
cette journée que viennent la calibration katz27 et le plancher de
300 lignes racontés en section 4A.4.

#### 8A.2 Le 7 décembre 2026 : bras 1, les champignons de 1987

Le bras 1 a posé la même question sur le dataset champignons
historique : le guide Audubon 1981 (G. H. Lincoff, Knopf), numérisé
et donné par Jeff Schlimmer en 1987, UCI dataset n° 73. 8 124
descriptions d'échantillons **hypothétiques** — des combinaisons
fabriquées à partir du guide, pas des spécimens — 23 espèces
d'*Agaricus* et de *Lepiota*, uniquement des mots humains (couleurs,
odeurs, formes), aucune mesure. La campagne a travaillé sur un
échantillon stratifié de 357 lignes, 23 flux, chaque flux servant de
loupe à tour de rôle côté moteur 1 (23 loupes), champion sous la
seule loupe class, ablation flux par flux des deux côtés, 13 948
évaluations au total.

Ce qui en est sorti : ablation moteur 1 de 10,2 % en moyenne sur les
23 loupes (12,8 % sous la seule loupe class), ablation champion de
10,4 % concentrée sur trois cibles, ajout des peu communs 16,2 %
côté moteur 1 et 14,8 % côté champion — l'asymétrie ajout/retrait se
reproduit sur un deuxième terrain. Paires : changement 22,7 %,
annulation 21,8 %, synergie pure 3,2 %. Champion en FULL : 19 nuls
sur 22 cibles, 0 significatif. Katz pilote 2,3 % des signatures, et
les significatifs ne bougent pas entre variantes (18 = 18).
Concordance des moteurs 66,7 %, désaccords dans les deux sens. Le
bras 1 a été publié en entier le 8 décembre au matin dans le dépôt
public `FindPrint/universal-log-mushroom-tension`, checkpoints
individuels inclus, selon le décret « toujours tout publier ».

#### 8A.3 Le bras 2 dans cette histoire

Le bras 2 change de terrain à l'intérieur des champignons : 173
espèces réelles du guide Hardin 1999 au lieu d'échantillons
hypothétiques de 23 espèces, 151 flux traits au lieu de 23, les
premiers traits quasi mesurés (trois tailles en intervalles, la
saison), deux loupes au lieu de 23, ablation champion par bloc au
lieu de par flux. La question gelée était de savoir si les traits
quasi mesurés changent la lecture, et où ce système se situe dans la
mesure de contextualité.

Ce qui se reproduit sur les trois terrains, c'est le **motif**, pas le
niveau des taux : l'asymétrie ajout/retrait (13,8 % contre 10,1 % le
6 décembre ; 16,2 % contre 10,2 % au bras 1 ; 11,8 % contre 5,6 % et
2,8 % ici), la concentration de la contextualité sur une minorité de
cibles, l'annulation qui domine la synergie pure dans les paires,
Katz qui pilote rarement sur les champignons (2,3 %, puis 2,5 % et
3,2 %) contrairement aux systèmes du 6 décembre (11,7 %). Ce qui
change selon le terrain : le sens du déplacement des significatifs
entre variantes (perte nette le 6 décembre, aucun changement au
bras 1, gain net ici), le niveau de concordance et sa composition,
et les pivots de tête — ici, la structure des manquants du guide.
Les niveaux de taux dépendent du grain (151 flux de contexte contre
21), du nombre de cibles et de la taille de l'échantillon ; les
comparer sans nommer le grain serait une erreur de lecture. C'est
pour cela que le tableau maître de la section 8 donne, pour chaque
ligne, pourquoi elle n'est pas directement comparable.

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


### 9A. Foire aux questions — ce qu'un lecteur se demanderait

**Est-ce que ce travail dit quelles espèces sont comestibles ?**
Non. Il ne prédit rien et ne classe aucune espèce. La classe
(comestible certain contre vénéneux ou inconnu) sert uniquement de
loupe : un point de vue de tri. Aucune conclusion du rapport ne dit
« cette espèce est comestible » ou « ce trait rend vénéneux ». Pour
savoir si un champignon se mange, ce rapport ne sert à rien ; il
cartographie la structure des fiches d'un guide.

**Pourquoi deux loupes, et pourquoi ne jamais les fusionner ?**
Parce que chaque loupe est un point de vue différent sur le même
système : trier par comestibilité ou trier par famille ne met pas les
espèces dans le même ordre, et les mesures de forme du résidu
dépendent de cet ordre. Les deux loupes ne racontent pas la même
histoire (section 7) : sous class, le moteur 1 est plus sensible au
contexte ; sous family, c'est le champion, et la saison y devient
pivot de tête. Moyenner les deux colonnes donnerait un nombre qui ne
décrit aucun point de vue réel. On rapporte donc les deux, côte à
côte, toujours.

**Pourquoi « descriptif seulement » ? Les chiffres sont-ils faux ?**
Les chiffres sont exacts au sens du comptage : 58 064 évaluations,
comptes gelés respectés, taux calculés sur les fichiers. « Descriptif »
parle du statut des conclusions : la calibration a montré que
l'instrument tient son taux d'erreur promis à partir de 300 lignes ;
ici il y en a 173. On décrit donc ce que l'instrument voit sur ce
système, sans affirmer que les significatifs tiendraient comme des
découvertes statistiques. C'est une limite de revendication, pas une
erreur de calcul.

**Pourquoi p = 0,0294 partout où c'est significatif ?**
Parce que le champion compare le réel à 33 substituts : 34 valeurs en
tout. Le plus petit p possible est 1/34 = 0,0294, quand le réel est
strictement le plus extrême des 34. La barre choisie avant la
campagne est α = 0,03 ; seul ce premier pas passe dessous. Tous les
significatifs sont donc exactement au plancher de la grille. Avec
plus de substituts, la grille serait plus fine, mais chaque analyse
coûterait plus cher ; le choix de 33 substituts est celui du design
gelé, hérité de la calibration.

**C'est quoi, un flux peu commun ? Il est dans le guide ?**
Non. Les trois flux peu communs sont fabriqués par nous, à partir des
fréquences des traits sur les 173 espèces : en moyenne, à quel point
les traits d'une espèce sont rares ; combien de traits rares elle
porte ; comment ses rangs de rareté sont dispersés. Ils ne
contiennent ni la classe ni la famille. Le test est : ajoutés au
contexte, ces résumés de rareté changent-ils la conclusion plus
souvent qu'un flux ordinaire retiré ? Oui, ici comme aux deux
campagnes précédentes. C'est un fait sur la réaction de l'instrument
au contexte, pas un trait biologique.

**Pourquoi les manquants dominent-ils les pivots ?**
Parce que les trous du guide ne sont pas répartis au hasard : quelles
espèces ont une fiche incomplète, et pour quels traits, suit la
structure du guide et de ses familles. Les indicateurs `__manquant`
portent cette structure, et l'instrument la voit comme une pièce de
contexte qui pèse lourd. C'est un résultat sur les fiches, pas sur
les champignons : savoir pour quelles espèces le guide ne dit rien
change la conclusion plus souvent que la plupart des informations
écrites.

**Le champion et le moteur 1 se contredisent-ils ?**
Ils ne mesurent pas la même chose de la même façon : le moteur 1
lit le résidu trié par la loupe avec quatre mesures comparées à des
mélanges par blocs ; le champion le lit dans l'ordre du fichier avec
29 estimateurs comparés à des substituts IAAFT. Ils s'accordent à
84–85 %, presque uniquement sur le vide (0 double structure sous
class, 1 sous family). Quand l'un voit une structure, l'autre
l'absorbe presque toujours. Aucun des deux ne valide l'autre ; le
désaccord est une information sur les instruments autant que sur le
système.

**Pourquoi katz27 plutôt qu'agents28 ? Katz est-il un mauvais agent ?**
Non. Katz reste parmi les 29 agents observés et rapportés. La
question est seulement sa place dans le test global : la calibration
sur systèmes nuls connus a montré qu'avec Katz dans le MaxT, le taux
de faux positifs gonfle sur les systèmes autocorrélés, et que sans
lui il revient au niveau promis, à puissance égale (section 4A.4).
katz27 est donc la variante principale, agents28 le témoin, et les
deux sont toujours rapportées. Sur ce bras, l'exclusion crée plus de
significatifs qu'elle n'en retire ; à n = 173, en descriptif, cela ne
se lit ni comme inflation ni comme puissance.

**Les tailles mesurées changent-elles la lecture, finalement ?**
Elles apparaissent, sans dominer. Le diamètre maximal du chapeau est
significatif au plancher sous class côté champion et très sensible
côté moteur 1 ; la saison est pivot de tête sous family côté
champion. Mais aucun flux de taille n'est dans le top 8 des pivots
moteur 1, où règnent les indicateurs de manquants. Et ce sont des
intervalles écrits dans un guide, pas des mesures sur des spécimens.

**Qu'est-ce qui ferait changer ces conclusions ?**
Un autre encodage (la sensibilité à l'encodage est prouvée depuis le
27 octobre sur le dataset de 1987), un autre ordre des lignes pour le
champion, plus d'espèces pour passer le plancher de 300, ou des
spécimens réellement mesurés au lieu de fiches de guide. Chacune de
ces suites demanderait un nouveau protocole gelé et le go de Zackary ;
aucune n'est lancée.

**Où sont les données et le code, et puis-je refaire les calculs ?**
Tout est dans le dossier de campagne, inventaire et commandes exactes
en sections 11 et 11A. Les données sources sont sous licence CC BY
4.0 (miroir UCI) ; la provenance complète, les hachages et ce qui
manque sont dans `PROVENANCE.md`. Aucune licence n'est inventée pour
le reste : le rapport ne choisit pas de licence à la place de
Zackary.

---

## 10. Suites proposées — décisions de Zackary

1. **Publication complète**, selon le décret du 8 décembre 2026
   « toujours tout publier » : nouveau dépôt dédié structuré, README
   en français et en anglais avec reproduction pas à pas, rapport,
   protocole, provenance, données, résultats agrégés et checkpoints
   individuels, figures, code, `MANIFEST_SHA256.txt`, archive zip
   complète en Release. Nom proposé :
   `universal-log-mushroom-173-tension`. Rien n'est publié avant le
   mot de Zackary sur le nom. Ces versions claire et complète du rapport devraient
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

### 11A. Reproduction complète et inventaire chiffré

Cette section complète la section 11 : commandes exactes, dans
l'ordre, durées mesurées, hachages à vérifier, et l'inventaire
chiffré du dossier au moment de l'écriture de ce rapport complet.
L'archive zip de campagne (`champignons_173_especes_resultats.zip`)
contient 944 fichiers et pèse 14947594 octets ; elle a
été produite avant les versions claire et complète du rapport, qui
s'ajoutent au dossier sans modifier ni les résultats ni l'archive
d'origine. Toute republication complète devra régénérer manifeste et
archive pour inclure ces versions, selon le décret « toujours tout
publier ».

#### Commandes exactes, dans l'ordre

```bash
# 1. Récupérer les données sources (UCI 848, CC BY 4.0) et vérifier
#    les hachages de PROVENANCE.md, dont primary_data.csv :
#    3b17b673a568cb0c9181f6c8dfcbaf73c5697da32a7a9a73ee635668f0992b6d
curl -O https://archive.ics.uci.edu/static/public/848/secondary+mushroom+dataset.zip

# 2. Préparer les données encodées (E1 + R1 + flux peu communs).
#    Produit data/mushrooms_173_encoded.csv (SHA-256
#    7ecb60be8f07ce9d27c8d3b0156b292d0f49117aa662b9e1c2c4683c9fd59024)
#    et data/mapping_encodage.json (SHA-256
#    2a68916baa8c2e5eecbceb99d4d3fb823cc50fd008094f8e3a8359ac2d1b6060).
python3 preparer_donnees.py

# 3. Lancer la campagne complète, dans l'ordre moteur 1, paires,
#    champion. Lanceur reprenable : relancé après interruption, il
#    saute les checkpoints déjà écrits. PYTHONHASHSEED=0 est requis
#    pour la reproductibilité des graines.
PYTHONHASHSEED=0 bash run_campaign.sh

#    Sur la machine de campagne, le lancement réel du 8 décembre 2026
#    a été fait sous systemd, pour survivre aux déconnexions :
#    systemd-run --unit=mush173-campaign --collect \
#      --working-directory=/home/hatch/workspace/mushroom-173 \
#      /bin/bash /home/hatch/workspace/mushroom-173/run_campaign.sh

# 4. Vérifier les comptes et les hachages des trois CSV de résultats :
#    47 424 / 3 040 / 7 600 lignes de signatures, total 58 064.
wc -l results/moteur1_rotations_signatures.csv \
      results/moteur1_paires_top5.csv \
      results/champion_signatures.csv
sha256sum results/moteur1_rotations_signatures.csv \
          results/moteur1_paires_top5.csv \
          results/champion_signatures.csv
#    Attendus : e7711b98710e82d480dbd6cd8a08b880c9050a4bd62b5ca1805c779838a9f7d9
#               6d1c4b8c50b671911a187ac32c0b10cbddc8f7c828472855af4cc04d90f0aca6
#               6dafd83638ff48fc84ca83ee08d575d627239bc8fe670cf306627cdb3636a1d9

# 5. Recalculer tous les taux, pivots, concordances et listes.
python3 analyse_resultats.py

# 6. Figures et PDF. build_rapport.py produit les figures, le PDF
#    original, le manifeste et le zip ; build_rapport_clair.py produit
#    le PDF de la version claire ; build_rapport_complet.py produit le
#    PDF de ce rapport complet, sur la même voie (reportlab).
python3 build_rapport.py figures
python3 build_rapport_clair.py
python3 build_rapport_complet.py
```

Durées mesurées avant le lancement (micro-bancs du 8 décembre 2026,
n = 173, contexte 151) : moteur 1 environ 0,14 seconde par signature,
champion environ 1,39 seconde par analyse. Coût pur estimé du design
gelé : moteur 1 environ 1,8 heure, paires environ 0,1 heure,
champion environ 2,9 heures, total environ 4,9 heures sur la machine
de campagne (2 vCPU), hors redémarrages. Durée réelle écoulée le
8 décembre : 06 h 01 à 16 h 12 EST, redémarrages absorbés par les
checkpoints, rien perdu (chronologie en section 4B.2).

#### Inventaire chiffré du dossier

Au moment de l'écriture de ce rapport complet, le dossier
`~/workspace/mushroom-173/` contient 948 fichiers hors
caches Python, pour 60438051 octets au total. Les checkpoints
individuels sont regroupés par étape : moteur 1, 306 fichiers (304
checkpoints par (loupe, cible) + 2 agrégats par loupe) ; paires, 304
checkpoints ; champion, 304 checkpoints.

| Fichier ou dossier | Nombre de fichiers | Taille |
|---|---|---|
| `Champignons_173_especes_Rapport.pdf` | 1 | 239786 octets |
| `Champignons_173_especes_Rapport_clair.pdf` | 1 | 290575 octets |
| `MANIFEST_SHA256.txt` | 1 | 113261 octets |
| `PROTOCOLE.md` | 1 | 7342 octets |
| `PROVENANCE.md` | 1 | 6662 octets |
| `RAPPORT.md` | 1 | 18842 octets |
| `RAPPORT_CLAIR.md` | 1 | 68807 octets |
| `Universal-Log-V8-11-3-Agents-Monolith-tension-grammar-1.py` | 1 | 643157 octets |
| `Universal-Log-V8-11-3-Agents-Monolith-tension-grammar.py` | 1 | 642610 octets |
| `analyse_resultats.json` | 1 | 132126 octets |
| `analyse_resultats.py` | 1 | 13157 octets |
| `build_rapport.py` | 1 | 7375 octets |
| `build_rapport_clair.py` | 1 | 5924 octets |
| `campaign.log` | 1 | 90693 octets |
| `champignons_173_especes_resultats.zip` | 1 | 14947594 octets |
| `data/mapping_encodage.json` | 1 | 10204 octets |
| `data/mushrooms_173_encoded.csv` | 1 | 66308 octets |
| `data_raw/MushroomDataset.zip` | 1 | 473175 octets |
| `data_raw/MushroomDataset/primary_data.csv` | 1 | 22015 octets |
| `data_raw/MushroomDataset/primary_data_meta.txt` | 1 | 3568 octets |
| `data_raw/MushroomDataset/secondary_data.csv` | 1 | 2896328 octets |
| `data_raw/MushroomDataset/secondary_data_meta.txt` | 1 | 3176 octets |
| `data_raw/uci848.zip` | 1 | 473134 octets |
| `figures/fig1_retrait_ajout_par_loupe.png` | 1 | 66284 octets |
| `figures/fig2_pivots_bloc_champion.png` | 1 | 62253 octets |
| `figures/fig3_katz27_vs_agents28.png` | 1 | 100376 octets |
| `preparer_donnees.py` | 1 | 5555 octets |
| `results/champion/ (checkpoints)` | 304 | 2017948 octets |
| `results/champion_signatures.csv` | 1 | 1937002 octets |
| `results/moteur1/ (checkpoints)` | 306 | 23032910 octets |
| `results/moteur1_paires_top5.csv` | 1 | 294024 octets |
| `results/moteur1_rotations_signatures.csv` | 1 | 11419625 octets |
| `results/paires/ (checkpoints)` | 304 | 314022 octets |
| `run_campaign.sh` | 1 | 689 octets |
| `run_champion.py` | 1 | 4577 octets |
| `run_moteur1_rotations.py` | 1 | 3908 octets |
| `run_paires_top5.py` | 1 | 3059 octets |

Rôle de chaque pièce, en une phrase : `PROTOCOLE.md` est le protocole
gelé avant le lancement ; `PROVENANCE.md` nomme la source, la licence,
la nature des lignes, les manquants et les hachages ;
`data_raw/` garde l'archive UCI telle que téléchargée ;
`data/` garde les données encodées et la table d'encodage ;
`preparer_donnees.py` transforme l'une en l'autre ; les deux fichiers
`Universal-Log-V8-11-3-Agents-Monolith-tension-grammar*.py` sont les
moteurs, copiés tels quels du bras 1 et non modifiés ;
`run_moteur1_rotations.py`, `run_paires_top5.py` et `run_champion.py`
sont les lanceurs d'étape ; `run_campaign.sh` enchaîne les trois
étapes en mode reprenable ; `results/` contient les trois CSV
d'étapes et les checkpoints individuels ; `analyse_resultats.py` et
`analyse_resultats.json` contiennent le calcul et le résultat de tous
les taux cités ; `figures/` contient les trois figures ;
`build_rapport.py`, `build_rapport_clair.py` et
`build_rapport_complet.py` produisent les PDF ; `RAPPORT.md`,
`RAPPORT_CLAIR.md` et `RAPPORT_COMPLET.md` sont les trois versions du
rapport, de la plus dense à la plus détaillée, toutes conservées ;
`campaign.log` est le journal de la campagne, heures en UTC ;
`MANIFEST_SHA256.txt` est le manifeste de hachages du dépôt de
campagne ; `champignons_173_especes_resultats.zip` est l'archive
complète d'origine, 944 fichiers, checkpoints inclus.

### Hachage de ce document

Le SHA-256 du PDF de ce rapport complet,
`Champignons_173_especes_Rapport_complet.pdf`, est calculé après sa
génération et consigné à la fin de `RAPPORT_COMPLET.md`. Il ne peut
pas être écrit dans le PDF lui-même : ajouter le hachage dans le
fichier changerait le fichier, donc le hachage.

— TagPrint, 8 décembre 2026. Rapport complet écrit à la demande de
Zackary, sans enlever aucun détail des versions précédentes, en
ajoutant les données, l'instrument, les tableaux complets, les études
de cas, l'histoire, la FAQ et la reproduction pas à pas.

---

*Ajout post-génération (cette ligne et la suivante ne sont pas dans le
PDF, pour la raison expliquée en section 11A) : SHA-256 de
`Champignons_173_especes_Rapport_complet.pdf` (69 pages) =
`1c78650fa0925cfcbb174586d60818549ae5ea542a463eed1531ffb0adf72c86`.*
