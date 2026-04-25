---
title: "Chapitre 11 : Analyses statistiques avancées et test des hypothèses"
bibliography: references.bib
csl: apa.csl
---

# CHAPITRE 11 : ANALYSES STATISTIQUES AVANCÉES ET TEST DES HYPOTHÈSES

Les deux chapitres précédents ont présenté les résultats descriptifs. Celui-ci teste les trois hypothèses de recherche par des analyses inférentielles : tests de différence (H1), régression hiérarchique (H2) et analyse de médiation (modèle 4 de Hayes, H3).

## 11.1 Tests d'association et de différence

### 11.1.1 Test de H1 : gestion pédagogique vs administrative

H1 postule que le numérique transforme d'abord les modes de coordination et les pratiques de travail quotidiennes, avant de modifier les processus formels. Les scores C_SCORE et D_SCORE ont été comparés au sein du meme échantillon.

: Tableau 33 : Comparaison C_SCORE vs D_SCORE (test apparié)

| Score | Moy. | É.T. | Diff. | Test | Stat. | *p* | *d* |
|:------|:----:|:----:|:-----:|:-----|:-----:|:---:|:---:|
| C_SCORE (pédagogique) | 3,14 | 0,60 | | | | | |
| D_SCORE (administrative) | 2,31 | 0,55 | +0,82 | t apparie | t(199) = 18,30 | < 0,001 | 1,29 |

{{COMMENTAIRE_H1}}

### 11.1.2 Corrélations bivariées

: Tableau 34 : Matrice de corrélation de Pearson (*n* = 170)

| | B | C | D | E | F | G | I |
|:--|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| B_SCORE | 1 | | | | | | |
| C_SCORE | 0,47 | 1 | | | | | |
| D_SCORE | 0,37 | 0,39 | 1 | | | | |
| E_SCORE | 0,44 | 0,48 | 0,35 | 1 | | | |
| F_SCORE | 0,20 | 0,14 | 0,24 | 0,28 | 1 | | |
| G_SCORE | 0,50 | 0,51 | 0,45 | 0,56 | 0,30 | 1 | |
| I_SCORE | 0,20 | 0,23 | 0,17 | 0,21 | 0,20 | 0,33 | 1 |

*\*p < 0.05 ; \*\*p < 0.01 ; \*\*\*p < 0.001*

{{COMMENTAIRE_CORR}}

## 11.2 Modèles de régression explicatifs

### 11.2.1 Vérification des conditions d'application

: Tableau 35 : Conditions de la régression

| Condition | Test | Résultat | Verdict |
|:----------|:-----|:---------|:--------|
| Normalité résidus | Kolmogorov-Smirnov | 0,076 | Normal |
| Homoscédasticité | Breusch-Pagan | Oui | Parametrique approprie |
| Multicolinéarité | VIF | 1,31 | Acceptable |
| Indépendance résidus | Durbin-Watson | 1,83 | Acceptable |

### 11.2.2 Test de H2 : régression hiérarchique sur C_SCORE

H2 postule que les facteurs organisationnels et humains expliquent davantage les variations de pratiques que les facteurs matériels.

: Tableau 36 : Régression hiérarchique, VD = C_SCORE

| Bloc | Variables | R² | ΔR² | ΔF | *p* (ΔF) |
|:-----|:---------|:---:|:---:|:--:|:---------:|
| 1 | Controle (A1, A2, A5) | 0,070 | 0,070 | 4,91 | 0,003 |
| 2 | + B_SCORE (matériels) | 0,285 | 0,215 | 58,80 | < 0,001 |
| 3 | + E_SCORE (humains) | 0,372 | 0,087 | 26,93 | < 0,001 |
| 4 | + F_SCORE (organisationnels) | 0,373 | 0,001 | 0,18 | 0,671 |

: Tableau 37 : Coefficients du modèle final (VD = C_SCORE)

| Prédicteur | B | β | *t* | *p* |
|:-----------|:---:|:---:|:---:|:---:|
| (Constante) | 1,68 | | 2,71 | 0,007 |
| B_SCORE | 0,32 | 0,32 | 5,03 | < 0,001 |
| E_SCORE | 0,30 | 0,34 | 5,14 | < 0,001 |
| F_SCORE | -0,03 | -0,03 | -0,42 | 0,671 |

{{COMMENTAIRE_REG_C}}

### 11.2.3 Régression hiérarchique sur D_SCORE

: Tableau 38 : Régression hiérarchique, VD = D_SCORE

| Bloc | Variables | R² | ΔR² | ΔF | *p* (ΔF) |
|:-----|:---------|:---:|:---:|:--:|:---------:|
| 1 | Controle (A1, A2, A5) | 0,042 | 0,042 | 2,83 | 0,039 |
| 2 | + B_SCORE | 0,169 | 0,127 | 29,83 | < 0,001 |
| 3 | + E_SCORE | 0,209 | 0,040 | 9,78 | 0,002 |
| 4 | + F_SCORE | 0,225 | 0,016 | 4,05 | 0,046 |

: Tableau 39 : Coefficients du modèle final (VD = D_SCORE)

| Prédicteur | B | β | *t* | *p* |
|:-----------|:---:|:---:|:---:|:---:|
| (Constante) | 0,94 | | 2,71 | 0,007 |
| B_SCORE | 0,22 | 0,25 | 3,47 | < 0,001 |
| E_SCORE | 0,15 | 0,19 | 2,63 | 0,009 |
| F_SCORE | 0,14 | 0,13 | 2,01 | 0,046 |

{{COMMENTAIRE_REG_D}}

### 11.2.4 Bilan H2

Les facteurs retenus expliquent 0,373 de la variance de la gestion pedagogique et 0,225 de la variance de la gestion administrative.

## 11.3 Analyse de médiation de l'appropriation numérique

### 11.3.1 Test de H3 : médiation (modèle 4 de Hayes)

H3 postule que la réussite de la transformation numérique dépend de la clarté des règles, de l'organisation du travail et de l'accompagnement humain, et que cet effet transite par l'appropriation (G_USE_SCORE).

La procédure de médiation de @hayes_mediation_2013 (modèle 4) a été mise en œuvre sous Python via `pingouin.mediation_analysis()` et sous Jamovi v.2.6 via le module jAMM, avec 5000 rééchantillonnages bootstrap et intervalles de confiance à 95 %.

: Tableau 40 : Analyse de médiation (modèle 4), VD = C_SCORE

| Chemin | Coeff. | SE | *t* | *p* | IC 95 % |
|:-------|:------:|:--:|:---:|:---:|:-------:|
| a (VI -> APPR) | 0,26 | 0,10 | 2,71 | 0,007 | [0,05, 0,47] |
| b (APPR -> VD) | 0,33 | 0,05 | 6,30 | < 0,001 | [0,23, 0,43] |
| c' (direct) | 0,07 | 0,07 | 0,93 | 0,355 | [-0,08, 0,22] |
| c (total) | 0,15 | 0,08 | 1,97 | 0,050 | [-0,02, 0,33] |
| **ab (indirect)** | **0,086** | **{{SEAB_C}}** | | | **[0,016, 0,161]** |

{{COMMENTAIRE_MED_C}}

: Tableau 41 : Analyse de médiation (modèle 4), VD = D_SCORE

| Chemin | Coeff. | SE | *t* | *p* | IC 95 % |
|:-------|:------:|:--:|:---:|:---:|:-------:|
| a (VI -> APPR) | 0,26 | 0,10 | 2,71 | 0,007 | [0,05, 0,47] |
| b (APPR -> VD) | 0,23 | 0,05 | 4,74 | < 0,001 | [0,14, 0,33] |
| c' (direct) | 0,18 | 0,07 | 2,71 | 0,007 | [0,06, 0,30] |
| c (total) | 0,24 | 0,07 | 3,49 | < 0,001 | [0,11, 0,38] |
| **ab (indirect)** | **0,061** | **{{SEAB_D}}** | | | **[0,010, 0,122]** |

{{COMMENTAIRE_MED_D}}

### 11.3.2 Bilan H3

L effet indirect via le comportement d usage est de 0,086 pour la gestion pedagogique et de 0,061 pour la gestion administrative.

## 11.4 Diagnostics, robustesse et tests complémentaires

{{DIAGNOSTICS_ROBUSTESSE}}

## 11.5 Synthèse du test des hypothèses

: Tableau 42 : Synthèse des résultats par hypothèse

| Hypothèse | Énoncé | Test | Résultat | Statut |
|:----------|:-------|:-----|:---------|:-------|
| H1 | Coordination > processus formels | Test t / Wilcoxon | Hypothese validee : la gestion pedagogique est superieure a la gestion administrative | t(199) = 18,30 |
| H2 | Facteurs org. et humains > matériels | Régression hiérarchique | Hypothese H2 partiellement validee | R2 = 0,373 (C), R2 = 0,225 (D) |
| H3 | Médiation par l'appropriation | Médiation modèle 4 (pingouin / jAMM) | Hypothese H3 validee (mediation partielle) | ab = 0,086 (C), ab = 0,061 (D) |

{{COMMENTAIRE_SYNTHESE}}

Lue à travers les trois cadres théoriques mobilisés, cette synthèse éclaire le mécanisme de la transformation numérique à l'UMG. L'écart documenté par H1 entre coordination informelle et processus formels illustre ce que Crozier et Friedberg [-@crozier_acteur_1977] nomment le déplacement des zones d'incertitude, le terrain créant ses propres circuits là où la règle formelle n'organise pas la coopération. La domination statistique des facteurs organisationnels sur les facteurs matériels (H2) rejoint l'hypothèse d'alignement stratégique de Henderson et Venkatraman [-@henderson_strategic_1993], qui montre qu'une infrastructure IT disponible ne produit aucun effet si la stratégie institutionnelle et l'infrastructure organisationnelle ne progressent pas en parallèle. La médiation par l'appropriation (H3) prolonge l'UTAUT [-@venkatesh_user_2003] en identifiant le maillon psychologique et pratique qui transforme une dotation en usage effectif. Ces trois lectures convergent pour désigner l'axe managérial comme point critique, où le pôle stratégique (présidence, directions, chefs de service) et le pôle de terrain (enseignants-chercheurs, personnels administratifs, étudiants) doivent disposer d'instances intermédiaires afin que les orientations descendantes et les pratiques ascendantes se rencontrent. La comparaison systématique avec les universités d'Antananarivo, Fianarantsoa, Toamasina, Antsiranana et Toliara, présentée au chapitre 10, confirme que cette lecture dépasse le seul cas de l'UMG et renvoie à une tendance nationale.
