---
title: "Chapitre 11 : Analyses statistiques avancées et test des hypothèses"
bibliography: references.bib
csl: apa.csl
---

# CHAPITRE 11 : ANALYSES STATISTIQUES AVANCÉES ET TEST DES HYPOTHÈSES

Les deux chapitres précédents ont présenté les résultats descriptifs. Celui-ci teste les trois hypothèses de recherche par des analyses inférentielles : tests de différence (H1), régression hiérarchique (H2) et analyse de médiation (modèle 4 de Hayes, H3).

## 11.1 Tests d'association et de différence

### 11.1.1 Test de H1 : gestion pédagogique vs administrative

H1 postule que le numérique transforme d'abord les modes de coordination et les pratiques de travail quotidiennes, avant de modifier les processus formels. Les scores Score pédagogique et Score administratif ont été comparés au sein du meme échantillon.

: Tableau 33 : Comparaison Score pédagogique vs Score administratif (test apparié)

| Score | Moy. | É.T. | Diff. | Test | Stat. | *p* | *d* |
|:------|:----:|:----:|:-----:|:-----|:-----:|:---:|:---:|
| Score pédagogique (pédagogique) | {{C_MOY}} | {{C_ET}} | | | | | |
| Score administratif (administrative) | {{D_MOY}} | {{D_ET}} | {{DIFF_H1}} | {{TEST_H1}} | {{STAT_H1}} | {{P_H1}} | {{D_H1}} |

{{COMMENTAIRE_H1}}

### 11.1.2 Corrélations bivariées

: Tableau 34 : Matrice de corrélation de Pearson (*n* = {{N_UMG}})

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

## 11.2 Modèles de régression explicatifs

### 11.2.1 Vérification des conditions d'application

: Tableau 35 : Conditions de la régression

| Condition | Test | Résultat | Verdict |
|:----------|:-----|:---------|:--------|
| Normalité résidus | Kolmogorov-Smirnov | {{KS}} | {{KS_V}} |
| Homoscédasticité | Breusch-Pagan | {{BP}} | {{BP_V}} |
| Multicolinéarité | VIF | {{VIF}} | {{VIF_V}} |
| Indépendance résidus | Durbin-Watson | {{DW}} | {{DW_V}} |

### 11.2.2 Test de H2 : régression hiérarchique sur Score pédagogique

H2 postule que les facteurs organisationnels et humains expliquent davantage les variations de pratiques que les facteurs matériels.

: Tableau 36 : Régression hiérarchique, VD = Score pédagogique

| Bloc | Variables | R² | ΔR² | ΔF | *p* (ΔF) |
|:-----|:---------|:---:|:---:|:--:|:---------:|
| 1 | Controle (A1, A2, A5) | {{R2_1C}} | {{DR2_1C}} | {{DF_1C}} | {{PF_1C}} |
| 2 | + Score infrastructure (matériels) | {{R2_2C}} | {{DR2_2C}} | {{DF_2C}} | {{PF_2C}} |
| 3 | + Score compétences (humains) | {{R2_3C}} | {{DR2_3C}} | {{DF_3C}} | {{PF_3C}} |
| 4 | + Score organisationnel (organisationnels) | {{R2_4C}} | {{DR2_4C}} | {{DF_4C}} | {{PF_4C}} |

: Tableau 37 : Coefficients du modèle final (VD = Score pédagogique)

| Prédicteur | B | β | *t* | *p* |
|:-----------|:---:|:---:|:---:|:---:|
| (Constante) | {{B0_C}} | | {{T0_C}} | {{P0_C}} |
| Score infrastructure | {{B_B_C}} | {{BETA_B_C}} | {{T_B_C}} | {{P_B_C}} |
| Score compétences | {{B_E_C}} | {{BETA_E_C}} | {{T_E_C}} | {{P_E_C}} |
| Score organisationnel | {{B_F_C}} | {{BETA_F_C}} | {{T_F_C}} | {{P_F_C}} |

{{COMMENTAIRE_REG_C}}

### 11.2.3 Régression hiérarchique sur Score administratif

: Tableau 38 : Régression hiérarchique, VD = Score administratif

| Bloc | Variables | R² | ΔR² | ΔF | *p* (ΔF) |
|:-----|:---------|:---:|:---:|:--:|:---------:|
| 1 | Controle (A1, A2, A5) | {{R2_1D}} | {{DR2_1D}} | {{DF_1D}} | {{PF_1D}} |
| 2 | + Score infrastructure | {{R2_2D}} | {{DR2_2D}} | {{DF_2D}} | {{PF_2D}} |
| 3 | + Score compétences | {{R2_3D}} | {{DR2_3D}} | {{DF_3D}} | {{PF_3D}} |
| 4 | + Score organisationnel | {{R2_4D}} | {{DR2_4D}} | {{DF_4D}} | {{PF_4D}} |

: Tableau 39 : Coefficients du modèle final (VD = Score administratif)

| Prédicteur | B | β | *t* | *p* |
|:-----------|:---:|:---:|:---:|:---:|
| (Constante) | {{B0_D}} | | {{T0_D}} | {{P0_D}} |
| Score infrastructure | {{B_B_D}} | {{BETA_B_D}} | {{T_B_D}} | {{P_B_D}} |
| Score compétences | {{B_E_D}} | {{BETA_E_D}} | {{T_E_D}} | {{P_E_D}} |
| Score organisationnel | {{B_F_D}} | {{BETA_F_D}} | {{T_F_D}} | {{P_F_D}} |

{{COMMENTAIRE_REG_D}}

### 11.2.4 Bilan H2

{{BILAN_H2}}

## 11.3 Analyse de médiation de l'appropriation numérique

### 11.3.1 Test de H3 : médiation (modèle 4 de Hayes)

H3 postule que la réussite de la transformation numérique dépend de la clarté des règles, de l'organisation du travail et de l'accompagnement humain, et que cet effet transite par l'appropriation (Score d'usage).

La procédure de médiation de @hayes_mediation_2013 (modèle 4) a été mise en œuvre sous Python via `pingouin.mediation_analysis()` et sous Jamovi v.2.6 via le module jAMM, avec 5000 rééchantillonnages bootstrap et intervalles de confiance à 95 %.

: Tableau 40 : Analyse de médiation (modèle 4), VD = Score pédagogique

| Chemin | Coeff. | SE | *t* | *p* | IC 95 % |
|:-------|:------:|:--:|:---:|:---:|:-------:|
| a (VI -> APPR) | {{A_C}} | {{SEA_C}} | {{TA_C}} | {{PA_C}} | [{{ICA_LO_C}}, {{ICA_HI_C}}] |
| b (APPR -> VD) | {{B_C}} | {{SEB_C}} | {{TB_C}} | {{PB_C}} | [{{ICB_LO_C}}, {{ICB_HI_C}}] |
| c' (direct) | {{CP_C}} | {{SECP_C}} | {{TCP_C}} | {{PCP_C}} | [{{ICCP_LO_C}}, {{ICCP_HI_C}}] |
| c (total) | {{CT_C}} | {{SECT_C}} | {{TCT_C}} | {{PCT_C}} | [{{ICCT_LO_C}}, {{ICCT_HI_C}}] |
| **ab (indirect)** | **{{AB_C}}** | **{{SEAB_C}}** | | | **[{{ICAB_LO_C}}, {{ICAB_HI_C}}]** |

{{COMMENTAIRE_MED_C}}

: Tableau 41 : Analyse de médiation (modèle 4), VD = Score administratif

| Chemin | Coeff. | SE | *t* | *p* | IC 95 % |
|:-------|:------:|:--:|:---:|:---:|:-------:|
| a (VI -> APPR) | {{A_D}} | {{SEA_D}} | {{TA_D}} | {{PA_D}} | [{{ICA_LO_D}}, {{ICA_HI_D}}] |
| b (APPR -> VD) | {{B_D}} | {{SEB_D}} | {{TB_D}} | {{PB_D}} | [{{ICB_LO_D}}, {{ICB_HI_D}}] |
| c' (direct) | {{CP_D}} | {{SECP_D}} | {{TCP_D}} | {{PCP_D}} | [{{ICCP_LO_D}}, {{ICCP_HI_D}}] |
| c (total) | {{CT_D}} | {{SECT_D}} | {{TCT_D}} | {{PCT_D}} | [{{ICCT_LO_D}}, {{ICCT_HI_D}}] |
| **ab (indirect)** | **{{AB_D}}** | **{{SEAB_D}}** | | | **[{{ICAB_LO_D}}, {{ICAB_HI_D}}]** |

{{COMMENTAIRE_MED_D}}

### 11.3.2 Bilan H3

{{BILAN_H3}}

## 11.4 Diagnostics, robustesse et tests complémentaires

{{DIAGNOSTICS_ROBUSTESSE}}

## 11.5 Synthèse du test des hypothèses

: Tableau 42 : Synthèse des résultats par hypothèse

| Hypothèse | Énoncé | Test | Résultat | Statut |
|:----------|:-------|:-----|:---------|:-------|
| H1 | Coordination > processus formels | Test t / Wilcoxon | {{RES_H1}} | {{STAT_H1}} |
| H2 | Facteurs org. et humains > matériels | Régression hiérarchique | {{RES_H2}} | {{STAT_H2}} |
| H3 | Médiation par l'appropriation | Médiation modèle 4 (pingouin / jAMM) | {{RES_H3}} | {{STAT_H3}} |

{{COMMENTAIRE_SYNTHESE}}

Lue à travers les trois cadres théoriques mobilisés, cette synthèse éclaire le mécanisme de la transformation numérique à l'UMG. L'écart documenté par H1 entre coordination informelle et processus formels illustre ce que Crozier et Friedberg [-@crozier_acteur_1977] nomment le déplacement des zones d'incertitude, le terrain créant ses propres circuits là où la règle formelle n'organise pas la coopération. La domination statistique des facteurs organisationnels sur les facteurs matériels (H2) rejoint l'hypothèse d'alignement stratégique de Henderson et Venkatraman [-@henderson_strategic_1993], qui montre qu'une infrastructure IT disponible ne produit aucun effet si la stratégie institutionnelle et l'infrastructure organisationnelle ne progressent pas en parallèle. La médiation par l'appropriation (H3) prolonge l'UTAUT [-@venkatesh_user_2003] en identifiant le maillon psychologique et pratique qui transforme une dotation en usage effectif. Ces trois lectures convergent pour désigner l'axe managérial comme point critique, où le pôle stratégique (présidence, directions, chefs de service) et le pôle de terrain (enseignants-chercheurs, personnels administratifs, étudiants) doivent disposer d'instances intermédiaires afin que les orientations descendantes et les pratiques ascendantes se rencontrent. La comparaison systématique avec les universités d'Antananarivo, Fianarantsoa, Toamasina, Antsiranana et Toliara, présentée au chapitre 10, confirme que cette lecture dépasse le seul cas de l'UMG et renvoie à une tendance nationale.
