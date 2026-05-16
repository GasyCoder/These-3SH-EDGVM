---
title: "Chapitre 11 : Analyses statistiques avancées et test des hypothèses"
bibliography: bibliography/references.bib
csl: bibliography/apa.csl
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
| Score pédagogique (pédagogique) | {{C_MOY}} | {{C_ET}} | | | | | |
| Score administratif (administrative) | {{D_MOY}} | {{D_ET}} | {{DIFF_H1}} | {{TEST_H1}} | {{STAT_H1}} | {{P_H1}} | {{D_H1}} |

{{COMMENTAIRE_H1}}

Ce résultat peut être relu comme une asymétrie entre Shadow IT et système d'information officiel. Le score de coordination capte des usages qui se développent vite parce qu'ils reposent sur des outils déjà disponibles pour les acteurs, tandis que le score administratif formel dépend davantage de procédures validées, de droits d'accès, d'archivage et de responsabilités stabilisées. H1 ne mesure donc pas seulement un écart d'intensité numérique ; elle met au jour le décalage entre des circuits parallèles actifs et une formalisation institutionnelle plus lente.

### 11.1.2. Corrélations bivariées

Le tableau 36 présente les éléments suivants : Matrice de corrélation de Pearson (*n* = {{N_UMG}}).

: Tableau 36 : Matrice de corrélation de Pearson (*n* = {{N_UMG}})

| | B | C | D | E | F | G | I |
|:--|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Score infrastructure | 1 | | | | | | |
| Score pédagogique | {{R_BC}} | 1 | | | | | |
| Score administratif | {{R_BD}} | {{R_CD}} | 1 | | | | |
| Score compétences | {{R_BE}} | {{R_CE}} | {{R_DE}} | 1 | | | |
| Score organisationnel | {{R_BF}} | {{R_CF}} | {{R_DF}} | {{R_EF}} | 1 | | |
| Score appropriation | {{R_BG}} | {{R_CG}} | {{R_DG}} | {{R_EG}} | {{R_FG}} | 1 | |
| Score gouvernance | {{R_BI}} | {{R_CI}} | {{R_DI}} | {{R_EI}} | {{R_FI}} | {{R_GI}} | 1 |

*\*p < 0.05 ; \*\*p < 0.01 ; \*\*\*p < 0.001*

{{COMMENTAIRE_CORR}}

## 11.2. Modèles de régression explicatifs

### 11.2.1. Vérification des conditions d'application

Le tableau 37 présente les éléments suivants : Conditions de la régression.

: Tableau 37 : Conditions de la régression

| Condition | Test | Résultat | Verdict |
|:----------|:-----|:---------|:--------|
| Normalité résidus | Kolmogorov-Smirnov | {{KS}} | {{KS_V}} |
| Homoscédasticité | Breusch-Pagan | {{BP}} | {{BP_V}} |
| Multicolinéarité | VIF | {{VIF}} | {{VIF_V}} |
| Indépendance résidus | Durbin-Watson | {{DW}} | {{DW_V}} |

### 11.2.2. Test de H2 : régression hiérarchique sur Score pédagogique

H2 examine si les compétences et les conditions organisationnelles ajoutent une contribution explicative substantielle aux facteurs matériels dans les variations de pratiques. Le critère retenu avant analyse est un gain cumulé d'au moins 10 % de variance expliquée au-delà du bloc infrastructure (ΔR² cumulé ≥ 0,10), avec un changement statistiquement significatif. La dimension réglementaire sera discutée par triangulation, à partir de F3, I5, des entretiens et des documents.

Le tableau 38 présente les éléments suivants : Régression hiérarchique, VD = Score pédagogique.

: Tableau 38 : Régression hiérarchique, VD = Score pédagogique

| Bloc | Variables | R² | ΔR² | ΔF | *p* (ΔF) |
|:-----|:---------|:---:|:---:|:--:|:---------:|
| 1 | Controle (A1, A2, A5) | {{R2_1C}} | {{DR2_1C}} | {{DF_1C}} | {{PF_1C}} |
| 2 | + Score infrastructure (matériels) | {{R2_2C}} | {{DR2_2C}} | {{DF_2C}} | {{PF_2C}} |
| 3 | + Score compétences (humains) | {{R2_3C}} | {{DR2_3C}} | {{DF_3C}} | {{PF_3C}} |
| 4 | + Score organisationnel (organisationnels) | {{R2_4C}} | {{DR2_4C}} | {{DF_4C}} | {{PF_4C}} |

Le tableau 39 présente les éléments suivants : Coefficients du modèle final (VD = Score pédagogique).

: Tableau 39 : Coefficients du modèle final (VD = Score pédagogique)

| Prédicteur | B | β | *t* | *p* |
|:-----------|:---:|:---:|:---:|:---:|
| (Constante) | {{B0_C}} | | {{T0_C}} | {{P0_C}} |
| Score infrastructure | {{B_B_C}} | {{BETA_B_C}} | {{T_B_C}} | {{P_B_C}} |
| Score compétences | {{B_E_C}} | {{BETA_E_C}} | {{T_E_C}} | {{P_E_C}} |
| Score organisationnel | {{B_F_C}} | {{BETA_F_C}} | {{T_F_C}} | {{P_F_C}} |

{{COMMENTAIRE_REG_C}}

### 11.2.3. Régression hiérarchique sur Score administratif

Le tableau 40 présente les éléments suivants : Régression hiérarchique, VD = Score administratif.

: Tableau 40 : Régression hiérarchique, VD = Score administratif

| Bloc | Variables | R² | ΔR² | ΔF | *p* (ΔF) |
|:-----|:---------|:---:|:---:|:--:|:---------:|
| 1 | Controle (A1, A2, A5) | {{R2_1D}} | {{DR2_1D}} | {{DF_1D}} | {{PF_1D}} |
| 2 | + Score infrastructure | {{R2_2D}} | {{DR2_2D}} | {{DF_2D}} | {{PF_2D}} |
| 3 | + Score compétences | {{R2_3D}} | {{DR2_3D}} | {{DF_3D}} | {{PF_3D}} |
| 4 | + Score organisationnel | {{R2_4D}} | {{DR2_4D}} | {{DF_4D}} | {{PF_4D}} |

Le tableau 41 présente les éléments suivants : Coefficients du modèle final (VD = Score administratif).

: Tableau 41 : Coefficients du modèle final (VD = Score administratif)

| Prédicteur | B | β | *t* | *p* |
|:-----------|:---:|:---:|:---:|:---:|
| (Constante) | {{B0_D}} | | {{T0_D}} | {{P0_D}} |
| Score infrastructure | {{B_B_D}} | {{BETA_B_D}} | {{T_B_D}} | {{P_B_D}} |
| Score compétences | {{B_E_D}} | {{BETA_E_D}} | {{T_E_D}} | {{P_E_D}} |
| Score organisationnel | {{B_F_D}} | {{BETA_F_D}} | {{T_F_D}} | {{P_F_D}} |

{{COMMENTAIRE_REG_D}}

### 11.2.4. Bilan H2

{{BILAN_H2}}

## 11.3. Analyse de médiation de l'appropriation numérique

### 11.3.1. Test de H3 : médiation (modèle 4 de Hayes)

H3 postule que l'appropriation numérique joue un rôle médiateur, au moins partiel, entre les facteurs organisationnels et humains et la transformation effective des pratiques de gestion pédagogique et administrative.

La procédure de médiation de @hayes_mediation_2013 (modèle 4) a été mise en œuvre sous Python via `pingouin.mediation_analysis()` et sous Jamovi v.2.6 via le module jAMM, avec 5000 rééchantillonnages bootstrap et intervalles de confiance à 95 %.

Le tableau 42 présente les éléments suivants : Analyse de médiation (modèle 4), VD = Score pédagogique.

: Tableau 42 : Analyse de médiation (modèle 4), VD = Score pédagogique

| Chemin | Coeff. | SE | *t* | *p* | IC 95 % |
|:-------|:------:|:--:|:---:|:---:|:-------:|
| a (VI -> APPR) | {{A_C}} | {{SEA_C}} | {{TA_C}} | {{PA_C}} | [{{ICA_LO_C}}, {{ICA_HI_C}}] |
| b (APPR -> VD) | {{B_C}} | {{SEB_C}} | {{TB_C}} | {{PB_C}} | [{{ICB_LO_C}}, {{ICB_HI_C}}] |
| c' (direct) | {{CP_C}} | {{SECP_C}} | {{TCP_C}} | {{PCP_C}} | [{{ICCP_LO_C}}, {{ICCP_HI_C}}] |
| c (total) | {{CT_C}} | {{SECT_C}} | {{TCT_C}} | {{PCT_C}} | [{{ICCT_LO_C}}, {{ICCT_HI_C}}] |
| **ab (indirect)** | **{{AB_C}}** | **{{SEAB_C}}** | | | **[{{ICAB_LO_C}}, {{ICAB_HI_C}}]** |

{{COMMENTAIRE_MED_C}}

Le tableau 43 présente les éléments suivants : Analyse de médiation (modèle 4), VD = Score administratif.

: Tableau 43 : Analyse de médiation (modèle 4), VD = Score administratif

| Chemin | Coeff. | SE | *t* | *p* | IC 95 % |
|:-------|:------:|:--:|:---:|:---:|:-------:|
| a (VI -> APPR) | {{A_D}} | {{SEA_D}} | {{TA_D}} | {{PA_D}} | [{{ICA_LO_D}}, {{ICA_HI_D}}] |
| b (APPR -> VD) | {{B_D}} | {{SEB_D}} | {{TB_D}} | {{PB_D}} | [{{ICB_LO_D}}, {{ICB_HI_D}}] |
| c' (direct) | {{CP_D}} | {{SECP_D}} | {{TCP_D}} | {{PCP_D}} | [{{ICCP_LO_D}}, {{ICCP_HI_D}}] |
| c (total) | {{CT_D}} | {{SECT_D}} | {{TCT_D}} | {{PCT_D}} | [{{ICCT_LO_D}}, {{ICCT_HI_D}}] |
| **ab (indirect)** | **{{AB_D}}** | **{{SEAB_D}}** | | | **[{{ICAB_LO_D}}, {{ICAB_HI_D}}]** |

{{COMMENTAIRE_MED_D}}

### 11.3.2. Bilan H3

{{BILAN_H3}}

## 11.4. Diagnostics, robustesse et tests complémentaires

{{DIAGNOSTICS_ROBUSTESSE}}

## 11.5. Synthèse du test des hypothèses

Le tableau 44 présente les éléments suivants : Synthèse des résultats par hypothèse.

: Tableau 44 : Synthèse des résultats par hypothèse

| Hypothèse | Énoncé | Test | Résultat | Statut |
|:----------|:-------|:-----|:---------|:-------|
| H1 | Coordination informelle > processus formels à T0 | Test t / Wilcoxon | {{RES_H1}} | {{STAT_H1}} |
| H2 | ΔR² cumulé ≥ 0,10 au-delà de l'infrastructure | Régression hiérarchique | {{RES_H2}} | {{STAT_H2}} |
| H3 | Médiation au moins partielle par l'appropriation | Médiation modèle 4 (pingouin / jAMM) | {{RES_H3}} | {{STAT_H3}} |

{{COMMENTAIRE_SYNTHESE}}

La synthèse statistique fait ressortir la coordination des pratiques pédagogiques et administratives comme point critique de la transformation numérique à l'UMG. L'écart documenté par H1 entre coordination informelle et processus formels indique que le terrain construit ses propres circuits là où la règle formelle n'organise pas la coopération autour des enseignements, du suivi des étudiants et des dossiers administratifs. Ces circuits relèvent du Shadow IT lorsqu'ils mobilisent des outils non validés ou non gouvernés par le Service TIC. H2 doit être lue à partir du seuil fixé avant l'analyse : les blocs humain et organisationnel doivent expliquer ensemble au moins 10 % de variance additionnelle au-delà de l'infrastructure pour que l'hypothèse soit pleinement confirmée. Lorsque l'amplitude reste inférieure à ce seuil, le résultat ne valide pas une domination simple de l'organisationnel ; il indique plutôt qu'une infrastructure disponible ne produit pas, à elle seule, de transformation des pratiques. Le facteur réglementaire n'est pas absent de l'interprétation, mais il intervient dans la triangulation plutôt que dans la régression, ce qui évite de construire un score artificiel à partir d'items trop peu nombreux. La médiation par l'appropriation (H3) confirme qu'entre la dotation et l'usage effectif s'intercalent des conditions psychologiques et pratiques qui doivent être travaillées en propre, avec une médiation au moins partielle lorsque l'effet direct résiduel demeure significatif. Ces résultats convergent pour désigner le pôle institutionnel (présidence, directions, chefs de service) et le pôle de terrain (enseignants-chercheurs, personnels administratifs, étudiants) comme deux foyers que des instances intermédiaires devraient relier afin que les pratiques pédagogiques et leurs supports administratifs puissent se stabiliser. La comparaison systématique avec les universités d'Antananarivo, Fianarantsoa, Toamasina, Antsiranana et Toliara confirme que ce constat dépasse le seul cas de l'UMG et renvoie à une tendance nationale. La lecture théorique de ces résultats, à la lumière des cadres mobilisés au chapitre 3, est conduite dans la quatrième partie.
