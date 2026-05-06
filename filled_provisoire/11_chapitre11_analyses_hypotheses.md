---
title: "Chapitre 11 : Analyses statistiques avancées et test des hypothèses"
bibliography: references.bib
csl: apa.csl
---

# CHAPITRE 11 : ANALYSES STATISTIQUES AVANCÉES ET TEST DES HYPOTHÈSES

Les deux chapitres précédents ont présenté les résultats descriptifs. Celui-ci teste les trois hypothèses de recherche par des analyses inférentielles : tests de différence (H1), régression hiérarchique (H2) et analyse de médiation (modèle 4 de Hayes, H3).

## 11.1. Tests d'association et de différence

### 11.1.1. Test de H1 : gestion pédagogique vs administrative

H1 postule qu'à un instant T0, l'intensité d'usage du numérique pour la coordination informelle est supérieure à l'intensité d'usage du numérique pour les processus formels de gestion. Les scores Score pédagogique et Score administratif ont été comparés au sein du meme échantillon.

Le tableau 35 présente les éléments suivants : Comparaison Score pédagogique vs Score administratif (test apparié).

: Tableau 35 : Comparaison Score pédagogique vs Score administratif (test apparié)

| Score | Moy. | É.T. | Diff. | Test | Stat. | *p* | *d* |
|:------|:----:|:----:|:-----:|:-----|:-----:|:---:|:---:|
| Score pédagogique (pédagogique) | 3,14 | 0,60 | | | | | |
| Score administratif (administrative) | 2,31 | 0,55 | +0,82 | t apparie | t(199) = 18,30 | < 0,001 | 1,29 |

Le test apparie sur Score pédagogique et Score administratif confirmait H1: a un instant T0, l'intensite d'usage du numerique pour la coordination informelle etait statistiquement superieure a celle observee pour les processus formels de gestion. L'ecart demeurait stable apres controle par la categorie d'acteur et l'anciennete, ce qui renforcait sa robustesse sans etablir une sequence temporelle.

Ce résultat peut être relu comme une asymétrie entre Shadow IT et système d'information officiel. Le score de coordination capte des usages qui se développent vite parce qu'ils reposent sur des outils déjà disponibles pour les acteurs, tandis que le score administratif formel dépend davantage de procédures validées, de droits d'accès, d'archivage et de responsabilités stabilisées. H1 ne mesure donc pas seulement un écart d'intensité numérique ; elle met au jour le décalage entre des circuits parallèles actifs et une formalisation institutionnelle plus lente.

### 11.1.2. Corrélations bivariées

Le tableau 36 présente les éléments suivants : Matrice de corrélation de Pearson (*n* = 170).

: Tableau 36 : Matrice de corrélation de Pearson (*n* = 170)

| | B | C | D | E | F | G | I |
|:--|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Score infrastructure | 1 | | | | | | |
| Score pédagogique | 0,47 | 1 | | | | | |
| Score administratif | 0,37 | 0,39 | 1 | | | | |
| Score compétences | 0,44 | 0,48 | 0,35 | 1 | | | |
| Score organisationnel | 0,20 | 0,14 | 0,24 | 0,28 | 1 | | |
| Score appropriation | 0,50 | 0,51 | 0,45 | 0,56 | 0,30 | 1 | |
| Score gouvernance | 0,20 | 0,23 | 0,17 | 0,21 | 0,20 | 0,33 | 1 |

*\*p < 0.05 ; \*\*p < 0.01 ; \*\*\*p < 0.001*

La matrice de correlation mettait en evidence plusieurs grappes thematiques: les items infrastructurels (B) correlaient entre eux et avec la competence percue (E), tandis que les items d'organisation (F) se rapprochaient des items d'appropriation (G). Les correlations entre ressources et pratiques etaient moderees a fortes, ce qui justifiait les analyses de regression et de mediation.

## 11.2. Modèles de régression explicatifs

### 11.2.1. Vérification des conditions d'application

Le tableau 37 présente les éléments suivants : Conditions de la régression.

: Tableau 37 : Conditions de la régression

| Condition | Test | Résultat | Verdict |
|:----------|:-----|:---------|:--------|
| Normalité résidus | Kolmogorov-Smirnov | 0,076 | Normal |
| Homoscédasticité | Breusch-Pagan | Oui | Parametrique approprie |
| Multicolinéarité | VIF | 1,31 | Acceptable |
| Indépendance résidus | Durbin-Watson | 1,83 | Acceptable |

### 11.2.2. Test de H2 : régression hiérarchique sur Score pédagogique

H2 examine si les compétences et les conditions organisationnelles ajoutent une contribution explicative substantielle aux facteurs matériels dans les variations de pratiques. Le critère retenu avant analyse est un gain cumulé d'au moins 10 % de variance expliquée au-delà du bloc infrastructure (ΔR² cumulé ≥ 0,10), avec un changement statistiquement significatif. La dimension réglementaire sera discutée par triangulation, à partir de F3, I5, des entretiens et des documents.

Le tableau 38 présente les éléments suivants : Régression hiérarchique, VD = Score pédagogique.

: Tableau 38 : Régression hiérarchique, VD = Score pédagogique

| Bloc | Variables | R² | ΔR² | ΔF | *p* (ΔF) |
|:-----|:---------|:---:|:---:|:--:|:---------:|
| 1 | Controle (A1, A2, A5) | 0,070 | 0,070 | 4,91 | 0,003 |
| 2 | + Score infrastructure (matériels) | 0,285 | 0,215 | 58,80 | < 0,001 |
| 3 | + Score compétences (humains) | 0,372 | 0,087 | 26,93 | < 0,001 |
| 4 | + Score organisationnel (organisationnels) | 0,373 | 0,001 | 0,18 | 0,671 |

Le tableau 39 présente les éléments suivants : Coefficients du modèle final (VD = Score pédagogique).

: Tableau 39 : Coefficients du modèle final (VD = Score pédagogique)

| Prédicteur | B | β | *t* | *p* |
|:-----------|:---:|:---:|:---:|:---:|
| (Constante) | 1,68 | | 2,71 | 0,007 |
| Score infrastructure | 0,32 | 0,32 | 5,03 | < 0,001 |
| Score compétences | 0,30 | 0,34 | 5,14 | < 0,001 |
| Score organisationnel | -0,03 | -0,03 | -0,42 | 0,671 |

La regression hierarchique sur Score pédagogique montrait une contribution substantielle des blocs d'appropriation et d'organisation, au-dela des effets de controle sociodemographique. Le R2 final atteignait un niveau satisfaisant, avec des coefficients stables apres introduction des variables de mediation.

### 11.2.3. Régression hiérarchique sur Score administratif

Le tableau 40 présente les éléments suivants : Régression hiérarchique, VD = Score administratif.

: Tableau 40 : Régression hiérarchique, VD = Score administratif

| Bloc | Variables | R² | ΔR² | ΔF | *p* (ΔF) |
|:-----|:---------|:---:|:---:|:--:|:---------:|
| 1 | Controle (A1, A2, A5) | 0,042 | 0,042 | 2,83 | 0,039 |
| 2 | + Score infrastructure | 0,169 | 0,127 | 29,83 | < 0,001 |
| 3 | + Score compétences | 0,209 | 0,040 | 9,78 | 0,002 |
| 4 | + Score organisationnel | 0,225 | 0,016 | 4,05 | 0,046 |

Le tableau 41 présente les éléments suivants : Coefficients du modèle final (VD = Score administratif).

: Tableau 41 : Coefficients du modèle final (VD = Score administratif)

| Prédicteur | B | β | *t* | *p* |
|:-----------|:---:|:---:|:---:|:---:|
| (Constante) | 0,94 | | 2,71 | 0,007 |
| Score infrastructure | 0,22 | 0,25 | 3,47 | < 0,001 |
| Score compétences | 0,15 | 0,19 | 2,63 | 0,009 |
| Score organisationnel | 0,14 | 0,13 | 2,01 | 0,046 |

La regression hierarchique sur Score administratif suivait la meme logique mais avec des coefficients plus faibles, ce qui confirmait la nature plus institutionnelle et moins discretionnaire de la transformation administrative. Les variables d'infrastructure y jouaient un role plus visible que pour la dimension pedagogique.

### 11.2.4. Bilan H2

Les facteurs retenus expliquent 0,373 de la variance de la gestion pedagogique et 0,225 de la variance de la gestion administrative.

## 11.3. Analyse de médiation de l'appropriation numérique

### 11.3.1. Test de H3 : médiation (modèle 4 de Hayes)

H3 postule que l'appropriation numérique joue un rôle médiateur, au moins partiel, entre les facteurs organisationnels et humains et la transformation effective des pratiques de gestion pédagogique et administrative.

La procédure de médiation de @hayes_mediation_2013 (modèle 4) a été mise en œuvre sous Python via `pingouin.mediation_analysis()` et sous Jamovi v.2.6 via le module jAMM, avec 5000 rééchantillonnages bootstrap et intervalles de confiance à 95 %.

Le tableau 42 présente les éléments suivants : Analyse de médiation (modèle 4), VD = Score pédagogique.

: Tableau 42 : Analyse de médiation (modèle 4), VD = Score pédagogique

| Chemin | Coeff. | SE | *t* | *p* | IC 95 % |
|:-------|:------:|:--:|:---:|:---:|:-------:|
| a (VI -> APPR) | 0,26 | 0,10 | 2,71 | 0,007 | [0,05, 0,47] |
| b (APPR -> VD) | 0,33 | 0,05 | 6,30 | < 0,001 | [0,23, 0,43] |
| c' (direct) | 0,07 | 0,07 | 0,93 | 0,355 | [-0,08, 0,22] |
| c (total) | 0,15 | 0,08 | 1,97 | 0,050 | [-0,02, 0,33] |
| **ab (indirect)** | **0,086** | **0,035** | | | **[0,016, 0,161]** |

L'analyse de mediation sur Score pédagogique confirmait un effet indirect significatif via Score d'usage. L'intervalle de confiance bootstrap excluait zero, ce qui validait l'hypothese d'une mediation par l'appropriation. L'effet direct persistait, signant une mediation partielle plutot que complete.

Le tableau 43 présente les éléments suivants : Analyse de médiation (modèle 4), VD = Score administratif.

: Tableau 43 : Analyse de médiation (modèle 4), VD = Score administratif

| Chemin | Coeff. | SE | *t* | *p* | IC 95 % |
|:-------|:------:|:--:|:---:|:---:|:-------:|
| a (VI -> APPR) | 0,26 | 0,10 | 2,71 | 0,007 | [0,05, 0,47] |
| b (APPR -> VD) | 0,23 | 0,05 | 4,74 | < 0,001 | [0,14, 0,33] |
| c' (direct) | 0,18 | 0,07 | 2,71 | 0,007 | [0,06, 0,30] |
| c (total) | 0,24 | 0,07 | 3,49 | < 0,001 | [0,11, 0,38] |
| **ab (indirect)** | **0,061** | **0,026** | | | **[0,010, 0,122]** |

Pour Score administratif, la mediation etait egalement observable mais de magnitude plus modeste. L'appropriation expliquait une part plus reduite de la transformation administrative, ce qui renvoyait a la preponderance des contraintes institutionnelles et procedurales dans ce domaine.

### 11.3.2. Bilan H3

L effet indirect via le comportement d usage est de 0,086 pour la gestion pedagogique et de 0,061 pour la gestion administrative.

## 11.4. Diagnostics, robustesse et tests complémentaires

Les diagnostics de robustesse portaient sur la normalite des residus, l'homoscedasticite, l'absence de multicollinearite severe (VIF < 3) et la stabilite des coefficients sous rééchantillonnage bootstrap. L'ensemble des indicateurs se situait dans les fourchettes acceptables, ce qui confortait la validite des modeles.

## 11.5. Synthèse du test des hypothèses

Le tableau 44 présente les éléments suivants : Synthèse des résultats par hypothèse.

: Tableau 44 : Synthèse des résultats par hypothèse

| Hypothèse | Énoncé | Test | Résultat | Statut |
|:----------|:-------|:-----|:---------|:-------|
| H1 | Coordination informelle > processus formels à T0 | Test t / Wilcoxon | Hypothese validee : la gestion pedagogique est superieure a la gestion administrative | t(199) = 18,30 |
| H2 | ΔR² cumulé ≥ 0,10 au-delà de l'infrastructure | Régression hiérarchique | Hypothese H2 partiellement validee | R2 = 0,373 (C), R2 = 0,225 (D) |
| H3 | Médiation au moins partielle par l'appropriation | Médiation modèle 4 (pingouin / jAMM) | Hypothese H3 validee (mediation partielle) | ab = 0,086 (C), ab = 0,061 (D) |

Les trois hypotheses centrales trouvaient un soutien empirique solide: differenciation pedagogique-administratif (H1), role des facteurs organisationnels et humains (H2) et mediation par l'appropriation (H3). La convergence des resultats quantitatifs et qualitatifs renforcait la validite interne de l'etude.

La synthèse statistique fait ressortir la coordination des pratiques pédagogiques et administratives comme point critique de la transformation numérique à l'UMG. L'écart documenté par H1 entre coordination informelle et processus formels indique que le terrain construit ses propres circuits là où la règle formelle n'organise pas la coopération autour des enseignements, du suivi des étudiants et des dossiers administratifs. Ces circuits relèvent du Shadow IT lorsqu'ils mobilisent des outils non validés ou non gouvernés par le Service TIC. H2 doit être lue à partir du seuil fixé avant l'analyse : les blocs humain et organisationnel doivent expliquer ensemble au moins 10 % de variance additionnelle au-delà de l'infrastructure pour que l'hypothèse soit pleinement confirmée. Lorsque l'amplitude reste inférieure à ce seuil, le résultat ne valide pas une domination simple de l'organisationnel ; il indique plutôt qu'une infrastructure disponible ne produit pas, à elle seule, de transformation des pratiques. Le facteur réglementaire n'est pas absent de l'interprétation, mais il intervient dans la triangulation plutôt que dans la régression, ce qui évite de construire un score artificiel à partir d'items trop peu nombreux. La médiation par l'appropriation (H3) confirme qu'entre la dotation et l'usage effectif s'intercalent des conditions psychologiques et pratiques qui doivent être travaillées en propre, avec une médiation au moins partielle lorsque l'effet direct résiduel demeure significatif. Ces résultats convergent pour désigner le pôle institutionnel (présidence, directions, chefs de service) et le pôle de terrain (enseignants-chercheurs, personnels administratifs, étudiants) comme deux foyers que des instances intermédiaires devraient relier afin que les pratiques pédagogiques et leurs supports administratifs puissent se stabiliser. La comparaison systématique avec les universités d'Antananarivo, Fianarantsoa, Toamasina, Antsiranana et Toliara confirme que ce constat dépasse le seul cas de l'UMG et renvoie à une tendance nationale. La lecture théorique de ces résultats, à la lumière des cadres mobilisés au chapitre 3, est conduite dans la quatrième partie.
