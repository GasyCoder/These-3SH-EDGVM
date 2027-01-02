---
title: "Chapitre 11 : Analyses statistiques avancées et test des hypothèses"
bibliography: bibliography/references.bib
csl: bibliography/apa.csl
---

# CHAPITRE 11 : ANALYSES STATISTIQUES AVANCÉES ET TEST DES HYPOTHÈSES

Les deux chapitres précédents ont présenté les résultats descriptifs. Celui-ci teste les trois hypothèses selon le plan fixé avant l'enquête (voir section 8.7.4). Chaque section rappelle la règle de décision, présente les calculs, puis indique la conclusion. Une analyse absente du plan déposé est signalée comme exploratoire.

## 11.1. Tests d'association et de différence

### 11.1.1. Test de H1 : coordination quotidienne et procédures officielles

H1 suppose qu'à un instant T0, l'intensité d'usage du numérique pour la coordination informelle est supérieure à celle observée pour les processus formels de gestion. Le test compare, chez une même personne, le score quotidien et le score officiel tirés de la question 4. L'hypothèse est confirmée si l'écart moyen est positif et significatif au seuil de 5 % pour l'ensemble des répondants de l'UMG. Le même calcul est repris dans chaque groupe, afin de distinguer un écart général d'un écart porté par un seul groupe. Il est refait dans les autres universités sur les six tâches communes.

La distribution des différences entre les deux scores détermine le choix entre le test t apparié et le test de Wilcoxon. {{COM_COND_H1}} Le tableau 38 présente les résultats.

: Tableau 38 : Test de H1, score quotidien et score officiel

| Répondants | *n* | Score quotidien | Score officiel | Écart moyen | Statistique et *p* | *d* de Cohen |
|:------------------------|:---------:|:-----------:|:-----------:|:-----------:|:------------:|:-----------:|
| **Ensemble UMG** | {{T38_TN}} | {{T38_TQ}} | {{T38_TO}} | {{T38_TE}} | {{T38_TS}} | {{T38_TD}} |
| PAT | {{T38_PN}} | {{T38_PQ}} | {{T38_PO}} | {{T38_PE}} | {{T38_PS}} | {{T38_PD}} |
| Enseignants | {{T38_EN}} | {{T38_EQ}} | {{T38_EO}} | {{T38_EE}} | {{T38_ES}} | {{T38_ED}} |
| Étudiants | {{T38_SN}} | {{T38_SQ}} | {{T38_SO}} | {{T38_SE}} | {{T38_SS}} | {{T38_SD}} |
| Autres universités, tâches communes | {{T38_VN}} | {{T38_VQ}} | {{T38_VO}} | {{T38_VE}} | {{T38_VS}} | {{T38_VD}} |

*Note : Les moyennes de l'ensemble donnent le même poids aux trois groupes. Le test porte sur les différences individuelles de tous les répondants. Le d de Cohen est calculé pour mesures appariées.*

{{COM_T38}}

Un écart positif indiquerait que le numérique s'est installé dans les échanges de tous les jours plus que dans les procédures. Il ne suffirait pas à établir un Shadow IT, puisqu'un échange numérique peut passer par un outil de l'université. Cette lecture suppose de rapprocher l'écart des outils réellement utilisés et des contournements présentés au tableau 32. Un écart nul ou négatif conduirait à rejeter H1 et à chercher, dans les entretiens, ce qui soutient la numérisation des procédures.

### 11.1.2. Corrélations entre les scores

Le tableau 39 présente les corrélations de Pearson entre les scores explicatifs et les quatre scores principaux. Il prépare les régressions et permet de vérifier que deux échelles différentes ne mesurent pas la même chose.

: Tableau 39 : Corrélations avec les quatre scores principaux à l'UMG

| Score | Score quotidien | Score officiel | Appropriation | Effets constatés |
|:------------------------------|:-------------:|:-------------:|:-------------:|:-------------:|
| Score d'incidents | {{T39_IN_Q}} | {{T39_IN_O}} | {{T39_IN_A}} | {{T39_IN_E}} |
| Savoir-faire | {{T39_SA_Q}} | {{T39_SA_O}} | {{T39_SA_A}} | {{T39_SA_E}} |
| Utilité perçue | {{T39_UT_Q}} | {{T39_UT_O}} | {{T39_UT_A}} | {{T39_UT_E}} |
| Facilité d'utilisation | {{T39_FA_Q}} | {{T39_FA_O}} | {{T39_FA_A}} | {{T39_FA_E}} |
| Influence sociale | {{T39_SO_Q}} | {{T39_SO_O}} | {{T39_SO_A}} | {{T39_SO_E}} |
| Indice des règles | {{T39_RE_Q}} | {{T39_RE_O}} | {{T39_RE_A}} | {{T39_RE_E}} |
| Fonctionnement de l'université | {{T39_FO_Q}} | {{T39_FO_O}} | {{T39_FO_A}} | {{T39_FO_E}} |
| Score officiel | {{T39_OF_Q}} | 1 | -- | -- |
| Appropriation du numérique | {{T39_AP_Q}} | {{T39_AP_O}} | 1 | -- |
| Effets constatés sur le service | {{T39_EF_Q}} | {{T39_EF_O}} | {{T39_EF_A}} | 1 |

*Note : \* p < 0,05 ; \*\* p < 0,01 ; \*\*\* p < 0,001. La matrice complète des onze scores est conservée dans le dossier d'analyse.*

La corrélation la plus forte entre deux scores explicatifs est de {{ENQ_R_MAX}}. {{COM_T39}}

## 11.2. Test de H2 : régressions hiérarchiques

H2 suppose qu'à équipement matériel comparable, les écarts d'intensité d'usage du numérique entre services s'expliquent davantage par les facteurs humains et organisationnels que par les seuls écarts d'infrastructure. Le critère fixé avant l'enquête est un apport cumulé d'au moins 10 % de variance expliquée au-delà du bloc matériel (ΔR² cumulé ≥ 0,10), avec un changement statistiquement significatif. La variable expliquée est le score officiel. La même régression sur le score quotidien est donnée à titre complémentaire.

La dimension réglementaire entre dans le calcul par l'indice des règles. Le contenu et la portée des textes sont discutés au chapitre 12, à partir des entretiens et des documents.

### 11.2.1. Vérification des conditions d'application

Le tableau 40 présente les vérifications faites avant de lire les régressions.

: Tableau 40 : Conditions d'application des régressions

| Condition | Vérification | Score officiel | Score quotidien | Décision |
|:----------------------|:----------------------------:|:------------:|:------------:|:------------:|
| Linéarité | Graphique des résidus | {{T40_L_O}} | {{T40_L_Q}} | {{T40_L_D}} |
| Normalité des résidus | Kolmogorov-Smirnov et graphique | {{T40_N_O}} | {{T40_N_Q}} | {{T40_N_D}} |
| Homoscédasticité | Breusch-Pagan | {{T40_H_O}} | {{T40_H_Q}} | {{T40_H_D}} |
| Multicolinéarité | VIF le plus élevé | {{T40_V_O}} | {{T40_V_Q}} | {{T40_V_D}} |
| Points influents | Distance de Cook la plus élevée | {{T40_C_O}} | {{T40_C_Q}} | {{T40_C_D}} |
| Ressemblance dans un même service | Part de variance entre services | {{T40_S_O}} | {{T40_S_Q}} | {{T40_S_D}} |

Les répondants d'un même service partagent les mêmes conditions de travail. Les erreurs types sont donc groupées par service ou établissement. {{COM_T40}}

### 11.2.2. Contribution des blocs matériel, humain et organisationnel

Les blocs sont introduits l'un après l'autre. Le tableau 41 indique ce que chacun ajoute à la variance expliquée.

: Tableau 41 : Régressions hiérarchiques, variance expliquée par bloc

| Bloc | Officiel, R² | Officiel, ΔR² | Officiel, *p* | Quotidien, R² | Quotidien, ΔR² | Quotidien, *p* |
|:------------------------------|:----------:|:----------:|:----------:|:----------:|:----------:|:----------:|
| 1. Contrôles (groupe, sexe, âge) | {{T41_1A}} | {{T41_1B}} | {{T41_1C}} | {{T41_1D}} | {{T41_1E}} | {{T41_1F}} |
| 2. Matériel (questions 7 à 10) | {{T41_2A}} | {{T41_2B}} | {{T41_2C}} | {{T41_2D}} | {{T41_2E}} | {{T41_2F}} |
| 3. Humain (questions 12 à 14) | {{T41_3A}} | {{T41_3B}} | {{T41_3C}} | {{T41_3D}} | {{T41_3E}} | {{T41_3F}} |
| 4. Organisationnel (questions 11, 15 et 16) | {{T41_4A}} | {{T41_4B}} | {{T41_4C}} | {{T41_4D}} | {{T41_4E}} | {{T41_4F}} |
| **Blocs 3 et 4 réunis, critère de H2** | -- | **{{T41_5B}}** | **{{T41_5C}}** | -- | **{{T41_5E}}** | **{{T41_5F}}** |

{{COM_T41}}

### 11.2.3. Coefficients des modèles complets

Le tableau 42 présente les coefficients une fois les quatre blocs introduits.

: Tableau 42 : Coefficients des modèles complets

| Variable | Officiel, B (erreur type) | Officiel, *p* | Quotidien, B (erreur type) | Quotidien, *p* |
|:------------------------------------|:-------------:|:-----------:|:-------------:|:-----------:|
| **Contrôles** |  |  |  |  |
| Enseignant (référence : PAT) | {{T42_G1_A}} | {{T42_G1_B}} | {{T42_G1_C}} | {{T42_G1_D}} |
| Étudiant (référence : PAT) | {{T42_G2_A}} | {{T42_G2_B}} | {{T42_G2_C}} | {{T42_G2_D}} |
| Femme (référence : homme) | {{T42_F_A}} | {{T42_F_B}} | {{T42_F_C}} | {{T42_F_D}} |
| 30 ans ou plus (référence : moins de 30 ans) | {{T42_A_A}} | {{T42_A_B}} | {{T42_A_C}} | {{T42_A_D}} |
| **Bloc matériel** |  |  |  |  |
| Score d'incidents | {{T42_IN_A}} | {{T42_IN_B}} | {{T42_IN_C}} | {{T42_IN_D}} |
| Ordinateur disponible | {{T42_OR_A}} | {{T42_OR_B}} | {{T42_OR_C}} | {{T42_OR_D}} |
| Connexion de l'université (référence : autre) | {{T42_CX_A}} | {{T42_CX_B}} | {{T42_CX_C}} | {{T42_CX_D}} |
| Dépense personnelle | {{T42_DP_A}} | {{T42_DP_B}} | {{T42_DP_C}} | {{T42_DP_D}} |
| **Bloc humain** |  |  |  |  |
| Savoir-faire | {{T42_SA_A}} | {{T42_SA_B}} | {{T42_SA_C}} | {{T42_SA_D}} |
| Formation suivie | {{T42_FM_A}} | {{T42_FM_B}} | {{T42_FM_C}} | {{T42_FM_D}} |
| Utilité perçue | {{T42_UT_A}} | {{T42_UT_B}} | {{T42_UT_C}} | {{T42_UT_D}} |
| Facilité d'utilisation | {{T42_FA_A}} | {{T42_FA_B}} | {{T42_FA_C}} | {{T42_FA_D}} |
| Influence sociale | {{T42_SO_A}} | {{T42_SO_B}} | {{T42_SO_C}} | {{T42_SO_D}} |
| **Bloc organisationnel** |  |  |  |  |
| Aide d'un service de l'université (référence : autre issue) | {{T42_AI_A}} | {{T42_AI_B}} | {{T42_AI_C}} | {{T42_AI_D}} |
| Indice des règles | {{T42_RE_A}} | {{T42_RE_B}} | {{T42_RE_C}} | {{T42_RE_D}} |
| Fonctionnement de l'université | {{T42_FO_A}} | {{T42_FO_B}} | {{T42_FO_C}} | {{T42_FO_D}} |

*Note : Un score d'incidents élevé signale des conditions dégradées, un coefficient négatif est donc attendu sur cette ligne. L'acceptation des outils est introduite par ses trois dimensions.*

{{COM_T42}}

### 11.2.4. Bilan de H2

{{ENQ_BILAN_H2}}

Trois issues sont possibles. Si le seuil est atteint et que le changement est significatif, H2 est fortement confirmée. Si l'apport des deux blocs est significatif mais inférieur à 10 %, H2 est partiellement validée. Si l'apport n'est pas significatif, H2 n'est pas confirmée. Dans ce dernier cas, le résultat ne prouverait pas que l'équipement suffit. Il indiquerait que les facteurs humains et organisationnels, tels qu'ils sont mesurés ici, ajoutent peu à l'explication.

## 11.3. Test de H3 : médiation par l'appropriation numérique

### 11.3.1. Résultats de l'analyse de médiation

H3 suppose que l'appropriation numérique joue un rôle médiateur, au moins partiel, entre les facteurs organisationnels et humains et la transformation effective des pratiques de gestion pédagogique et administrative. La variable de départ est le score de conditions, qui réunit les savoir-faire, la formation reçue, l'indice des règles et le fonctionnement de l'université. La variable médiatrice est l'appropriation, et la variable d'arrivée est le score des effets constatés sur le service.

L'analyse suit le modèle 4 [@hayes_mediation_2013], avec 5000 rééchantillonnages et le groupe comme variable de contrôle dans chaque équation. H3 est confirmée si l'intervalle de confiance à 95 % de l'effet indirect ne contient pas zéro. La médiation est dite partielle si l'effet direct reste significatif, et complète dans le cas contraire. Le calcul porte sur {{ENQ_N_H3}} répondants. Les {{ENQ_SANS_OUTIL}} personnes qui déclarent n'utiliser aucun outil numérique n'ont pas de score d'appropriation et sont décrites à part. Le tableau 43 présente les résultats.

: Tableau 43 : Médiation par l'appropriation, résultat principal

| Chemin | Coefficient | Erreur type | *p* | IC à 95 % |
|:------------------------------------|:------------:|:------------:|:------------:|:--------------:|
| a. Conditions vers appropriation | {{T43_A_B}} | {{T43_A_E}} | {{T43_A_P}} | {{T43_A_I}} |
| b. Appropriation vers effets constatés | {{T43_B_B}} | {{T43_B_E}} | {{T43_B_P}} | {{T43_B_I}} |
| c'. Effet direct des conditions | {{T43_C_B}} | {{T43_C_E}} | {{T43_C_P}} | {{T43_C_I}} |
| c. Effet total des conditions | {{T43_T_B}} | {{T43_T_E}} | {{T43_T_P}} | {{T43_T_I}} |
| **ab. Effet indirect par l'appropriation** | **{{T43_M_B}}** | **{{T43_M_E}}** | **{{T43_M_P}}** | **{{T43_M_I}}** |

{{COM_T43}}

Le tableau 44 présente les analyses complémentaires prévues. La première partie cherche quelle condition passe réellement par l'appropriation. La seconde remplace les effets déclarés par le score officiel ou par des faits.

: Tableau 44 : Médiation par l'appropriation, analyses complémentaires

| Analyse | *n* | Effet indirect | IC à 95 % | Lecture |
|:------------------------------------|:-----------:|:------------:|:-------------:|:--------------:|
| **Chaque condition, vers les effets constatés (question 19)** |  |  |  |  |
| Savoir-faire (question 12) | {{T44_1_N}} | {{T44_1_E}} | {{T44_1_I}} | {{T44_1_L}} |
| Formation reçue (question 13) | {{T44_2_N}} | {{T44_2_E}} | {{T44_2_I}} | {{T44_2_L}} |
| Indice des règles (question 15) | {{T44_3_N}} | {{T44_3_E}} | {{T44_3_I}} | {{T44_3_L}} |
| Fonctionnement de l'université (question 16) | {{T44_4_N}} | {{T44_4_E}} | {{T44_4_I}} | {{T44_4_L}} |
| **Conditions réunies, vers un autre résultat** |  |  |  |  |
| Score officiel (question 4) | {{T44_5_N}} | {{T44_5_E}} | {{T44_5_I}} | {{T44_5_L}} |
| Délai du dernier document (question 20) | {{T44_6_N}} | {{T44_6_E}} | {{T44_6_I}} | {{T44_6_L}} |
| Nombre de déplacements (question 20) | {{T44_7_N}} | {{T44_7_E}} | {{T44_7_I}} | {{T44_7_L}} |
| Outils encore utilisés (question 21) | {{T44_8_N}} | {{T44_8_E}} | {{T44_8_I}} | {{T44_8_L}} |

{{COM_T44}}

### 11.3.2. Bilan de H3

{{ENQ_BILAN_H3}}

Les conditions, l'appropriation et les effets sont déclarés par la même personne au même moment. Une médiation significative serait donc compatible avec le mécanisme supposé, sans démontrer une relation de cause à effet. Si elle apparaît dans les effets déclarés sans laisser de trace dans les délais, les déplacements ou les procédures, elle sera présentée comme une amélioration perçue et non comme une transformation établie.

## 11.4. Analyses de sensibilité

Les analyses de sensibilité annoncées au chapitre 8 vérifient que les conclusions ne dépendent pas d'un choix de calcul.

La première recalcule les tests avec les poids normalisés, qui redonnent à chaque groupe son importance dans la population. {{COM_REDRESSEMENT}}

La deuxième retire les énoncés jugés fragiles lors du contrôle des premiers retours ou de l'examen des échelles. {{COM_ENONCES}}

La troisième change les règles de calcul des scores. Elle exige 80 % de lignes renseignées au lieu de la moitié, puis corrige le score officiel de la moyenne de chaque tâche. {{COM_REGLES_CALCUL}}

La quatrième attribue la valeur la plus basse de l'échelle d'appropriation aux personnes qui n'utilisent aucun outil numérique. {{COM_SANS_OUTIL}}

La dernière reprend les analyses dans les sous-groupes dont l'effectif le permet. {{COM_SOUS_GROUPES}}

## 11.5. Synthèse du test des hypothèses

Le tableau 45 rappelle, pour chaque hypothèse, le critère fixé avant l'enquête, le résultat obtenu et la décision.

: Tableau 45 : Synthèse du test des hypothèses

| Hypothèse | Énoncé résumé | Critère fixé avant l'enquête | Résultat | Décision |
|:----------|:--------------------------------|:----------------------------:|:--------------:|:--------------:|
| H1 | À T0, le numérique est plus utilisé pour la coordination informelle que pour les processus formels | Écart moyen positif, p < 0,05 | {{T45_H1_R}} | {{T45_H1_D}} |
| H2 | À équipement comparable, les facteurs humains et organisationnels expliquent davantage les écarts entre services que l'infrastructure | ΔR² cumulé ≥ 0,10 au-delà du bloc matériel, p < 0,05 | {{T45_H2_R}} | {{T45_H2_D}} |
| H3 | L'appropriation joue un rôle médiateur, au moins partiel, entre les conditions et la transformation des pratiques | Intervalle de confiance à 95 % de l'effet indirect ne contenant pas zéro | {{T45_H3_R}} | {{T45_H3_D}} |

{{COM_T45}}

Ces tests indiquent si les relations supposées existent dans l'échantillon et quelle est leur ampleur. Ils ne disent pas comment elles se forment dans le travail quotidien, ce que le chapitre 12 examine à partir des entretiens, des observations et des documents. Les réponses des autres universités montrent si l'écart de H1 existe aussi hors de Mahajanga. Leur petit nombre ne permet pas de conclure à une situation nationale. La lecture théorique des résultats, à la lumière des cadres présentés au chapitre 3, est conduite dans la quatrième partie.
