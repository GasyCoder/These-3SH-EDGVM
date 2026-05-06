---
title: "Codebook des variables — Thèse BEZARA"
description: "Dictionnaire des variables aligné sur le questionnaire d'enquete"
---

# CODEBOOK DES VARIABLES

Ce document recense toutes les variables du questionnaire, leur codage SPSS et les analyses prévues. Chaque code correspond a une colonne dans le fichier de données SPSS.

---

## SECTION A : INFORMATIONS SOCIODÉMOGRAPHIQUES

| Code SPSS | Item questionnaire | Type | Modalités / Codage |
|:----------|:-------------------|:-----|:-------------------|
| A1 | Sexe | Nominale | 1 = Masculin, 2 = Féminin |
| A2 | Tranche d'age | Ordinale | 1 = Moins de 30 ans, 2 = 30-39, 3 = 40-49, 4 = 50+ |
| A3 | Catégorie professionnelle | Nominale | 1 = Enseignant-chercheur, 2 = Personnel administratif, 3 = Responsable pédagogique, 4 = Responsable TIC, 5 = Autre |
| A4 | Établissement de rattachement | Nominale | Texte libre (recodé : FM, FSTE, IUGM, IUTAM, ISSTM, IOSTM, ESCD, EDSP, ET, ELCI, EV, EP, ILCSS, UFRSS, ServCentr) |
| A5 | Ancienneté dans le poste actuel | Ordinale | 1 = Moins de 5 ans, 2 = 5-10 ans, 3 = 11-20 ans, 4 = Plus de 20 ans |
| A6 | Niveau d'étude le plus élevé | Ordinale | 1 = Licence, 2 = Master, 3 = Doctorat, 4 = Professorat, 5 = Autre |

---

## PARADONNÉES DE COLLECTE ET REDRESSEMENT

Ces variables ne correspondent pas à des items substantiels du questionnaire. Elles documentent la collecte, les biais possibles de canal et la pondération de redressement liée à la stratification non proportionnelle.

| Code SPSS | Variable | Type | Modalités / Calcul |
|:----------|:---------|:-----|:-------------------|
| CANAL_COLLECTE | Canal de réponse | Nominale | 1 = Courriel institutionnel, 2 = Messagerie professionnelle, 3 = Papier saisi ensuite, 4 = Relais institutionnel externe, 9 = Autre |
| STRATE_ACTEUR | Strate de redressement | Nominale | Catégorie d'acteur utilisée pour la pondération |
| POIDS_BRUT | Poids brut de strate | Continue | (N_h / N) / (n_h / n) |
| POIDS_NORM | Poids normalisé | Continue | POIDS_BRUT divisé par la moyenne des poids bruts |

---

## SECTION B : INFRASTRUCTURE ET ÉQUIPEMENTS (Likert 1-5)

*1 = Pas du tout d'accord, 2 = Pas d'accord, 3 = Neutre, 4 = D'accord, 5 = Tout a fait d'accord*

| Code SPSS | Item questionnaire | Dimension modèle |
|:----------|:-------------------|:----------------|
| B1 | Mon poste de travail dispose d'un ordinateur fonctionnel | Facteurs matériels |
| B2 | La connexion internet dans mon service est fiable et suffisante | Facteurs matériels |
| B3 | Les logiciels nécessaires a mon travail sont disponibles et a jour | Facteurs matériels |
| B4 | Le support technique est accessible en cas de panne ou de difficulté | Facteurs matériels |
| B5 | L'alimentation électrique est stable et permet de travailler sans interruption | Facteurs matériels |
| B6 | Les salles de cours disposent d'équipements numériques fonctionnels | Facteurs matériels |
| **B_SCORE** | **Score composite infrastructure** | **Moyenne (B1 a B6)** |

---

## SECTION C : PRATIQUES NUMÉRIQUES — GESTION PÉDAGOGIQUE (Likert 1-5)

| Code SPSS | Item questionnaire | Dimension modèle |
|:----------|:-------------------|:----------------|
| C1 | Les inscriptions et réinscriptions des étudiants sont gérées numériquement | Transformation pédagogique |
| C2 | Les notes et résultats d'examen sont saisis et diffusés par voie numérique | Transformation pédagogique |
| C3 | Les emplois du temps sont élaborés et communiqués via des outils numériques | Transformation pédagogique |
| C4 | Le suivi des parcours étudiants est assuré par un système d'information | Transformation pédagogique |
| C5 | Des plateformes pédagogiques en ligne sont utilisées pour l'enseignement | Transformation pédagogique |
| C6 | Les supports de cours sont partagés numériquement avec les étudiants | Transformation pédagogique |
| C7 | Les délibérations et procès-verbaux pédagogiques sont dématérialisés | Transformation pédagogique |
| **C_SCORE** | **Score composite gestion pédagogique** | **Moyenne (C1 a C7)** |

---

## SECTION D : PRATIQUES NUMÉRIQUES — GESTION ADMINISTRATIVE (Likert 1-5)

| Code SPSS | Item questionnaire | Dimension modèle |
|:----------|:-------------------|:----------------|
| D1 | Les procédures administratives courantes sont dématérialisées dans mon service | Transformation administrative |
| D2 | La gestion des ressources humaines utilise des outils numériques | Transformation administrative |
| D3 | Le suivi budgétaire et financier est informatisé | Transformation administrative |
| D4 | Les courriers et documents officiels circulent par voie numérique | Transformation administrative |
| D5 | Les archives administratives sont numérisées et accessibles | Transformation administrative |
| D6 | La traçabilité des procédures administratives est assurée par le numérique | Transformation administrative |
| **D_SCORE** | **Score composite gestion administrative** | **Moyenne (D1 a D6)** |

---

## SECTION E : COMPÉTENCES NUMÉRIQUES (Likert 1-5)

| Code SPSS | Item questionnaire | Dimension modèle |
|:----------|:-------------------|:----------------|
| E1 | Je maitrise les logiciels de bureautique nécessaires a mon travail | Facteurs humains |
| E2 | J'ai bénéficié d'une formation spécifique aux outils numériques de gestion | Facteurs humains |
| E3 | Je suis capable de résoudre des problèmes techniques courants | Facteurs humains |
| E4 | Je me sens a l'aise avec les plateformes numériques universitaires | Facteurs humains |
| E5 | Je suis ouvert(e) a l'apprentissage de nouveaux outils numériques | Facteurs humains |
| **E_SCORE** | **Score composite compétences numériques** | **Moyenne (E1 a E5)** |

---

## SECTION F : FACTEURS ORGANISATIONNELS (Likert 1-5)

| Code SPSS | Item questionnaire | Dimension modèle |
|:----------|:-------------------|:----------------|
| F1 | Les roles et responsabilités liés au numérique sont clairement définis dans mon service | Facteurs organisationnels |
| F2 | Ma hiérarchie soutient activement l'utilisation du numérique | Facteurs organisationnels |
| F3 | Des règles formelles encadrant l'usage des outils numériques | Facteurs organisationnels / réglementaires |
| F4 | Un budget est spécifiquement alloué aux activités numériques | Facteurs organisationnels |
| F5 | Il existe une stratégie numérique formalisée dans mon établissement | Facteurs organisationnels |
| **F_SCORE** | **Score composite facteurs organisationnels** | **Moyenne (F1 a F5)** |

---

## SECTION G : APPROPRIATION DU NUMÉRIQUE — TAM/UTAUT (Likert 1-5)

### G.1 Espérance de performance (utilité perçue)

| Code SPSS | Item questionnaire | Sous-dimension |
|:----------|:-------------------|:--------------|
| G1 | Le numérique améliore l'efficacité de mon travail quotidien | Performance expectancy |
| G2 | Le numérique me permet de gagner du temps dans mes taches | Performance expectancy |
| G3 | Le numérique améliore la qualité de la gestion pédagogique/administrative | Performance expectancy |
| **G_PE_SCORE** | **Score espérance de performance** | **Moyenne (G1 a G3)** |

### G.2 Espérance d'effort (facilité perçue)

| Code SPSS | Item questionnaire | Sous-dimension |
|:----------|:-------------------|:--------------|
| G4 | Les outils numériques mis a disposition sont faciles a utiliser | Effort expectancy |
| G5 | L'apprentissage des outils numériques ne demande pas un effort excessif | Effort expectancy |
| **G_EE_SCORE** | **Score espérance d'effort** | **Moyenne (G4, G5)** |

### G.3 Influence sociale

| Code SPSS | Item questionnaire | Sous-dimension |
|:----------|:-------------------|:--------------|
| G6 | Mes collègues m'encouragent a utiliser le numérique | Social influence |
| G7 | L'institution valorise l'usage du numérique dans la gestion | Social influence |
| **G_SI_SCORE** | **Score influence sociale** | **Moyenne (G6, G7)** |

### G.4 Conditions facilitatrices

| Code SPSS | Item questionnaire | Sous-dimension |
|:----------|:-------------------|:--------------|
| G8 | Je dispose des ressources nécessaires pour utiliser le numérique | Facilitating conditions |
| G9 | Une assistance technique est disponible en cas de besoin | Facilitating conditions |
| G10 | J'ai reçu une formation adaptée aux outils que je dois utiliser | Facilitating conditions |
| **G_FC_SCORE** | **Score conditions facilitatrices** | **Moyenne (G8 a G10)** |

### G.5 Comportement d'usage (appropriation effective)

| Code SPSS | Item questionnaire | Sous-dimension |
|:----------|:-------------------|:--------------|
| G11 | J'utilise quotidiennement des outils numériques dans mon travail | Behavioral intention / usage |
| G12 | J'ai adapté mes méthodes de travail pour intégrer le numérique | Appropriation |
| G13 | Je considère le numérique comme indispensable a mon activité | Appropriation |
| **G_USE_SCORE** | **Score comportement d'usage / appropriation** | **Moyenne (G11 a G13)** |

| **G_SCORE** | **Score global appropriation** | **Moyenne (G1 a G13)** |

---

## SECTION H : BESOINS PRIORITAIRES (Classement par rang, 1 a 6)

*1 = le plus prioritaire, 6 = le moins prioritaire*

| Code SPSS | Besoin | Type |
|:----------|:-------|:-----|
| H1 | Formation approfondie aux outils numériques | Rang (1-6) |
| H2 | Amélioration de la connexion internet | Rang (1-6) |
| H3 | Mise en place d'un système intégré de gestion | Rang (1-6) |
| H4 | Accompagnement technique de proximité | Rang (1-6) |
| H5 | Stratégie numérique institutionnelle claire | Rang (1-6) |
| H6 | Renouvellement des équipements informatiques | Rang (1-6) |

---

## SECTION I : GOUVERNANCE NUMÉRIQUE (Likert 1-5)

| Code SPSS | Item questionnaire | Dimension modèle |
|:----------|:-------------------|:----------------|
| I1 | La coordination des activités numériques entre services est efficace | Gouvernance |
| I2 | Les décisions relatives au numérique sont prises de manière transparente | Gouvernance |
| I3 | Il existe des mécanismes de suivi et d'évaluation des projets numériques | Gouvernance |
| I4 | Les acteurs sont impliqués dans les décisions relatives au numérique | Gouvernance |
| I5 | La gestion des données numériques respecte les règles de sécurité et de confidentialité | Gouvernance |
| **I_SCORE** | **Score composite gouvernance** | **Moyenne (I1 a I5)** |

---

## SECTION J : COMMENTAIRES ET SUGGESTIONS (Qualitatif)

| Code SPSS | Question | Type |
|:----------|:---------|:-----|
| J1 | Principaux obstacles a l'utilisation du numérique | Texte libre |
| J2 | Améliorations concrètes proposées | Texte libre |

---

## CORRESPONDANCE QUESTIONNAIRE — MODÈLE CONCEPTUEL — HYPOTHÈSES

| Dimension du modèle | Items questionnaire | Score composite | Hypothèse |
|:--------------------|:-------------------|:---------------|:----------|
| **Facteurs matériels** | B1-B6 | B_SCORE | H2 (VI) |
| **Facteurs humains / compétences** | E1-E5 | E_SCORE | H2, H3 (VI) |
| **Facteurs organisationnels** | F1-F5 | F_SCORE | H2, H3 (VI) |
| **Dimension réglementaire** | F3, I5, documents | Pas de score autonome | Triangulation H2 |
| **Appropriation (TAM/UTAUT)** | G1-G13 | G_SCORE | H3 (VM) |
| -- Espérance de performance | G1-G3 | G_PE_SCORE | |
| -- Espérance d'effort | G4-G5 | G_EE_SCORE | |
| -- Influence sociale | G6-G7 | G_SI_SCORE | |
| -- Conditions facilitatrices | G8-G10 | G_FC_SCORE | |
| -- Comportement d'usage | G11-G13 | G_USE_SCORE | |
| **Transformation pédagogique** | C1-C7 | C_SCORE | H1, H2, H3 (VD) |
| **Transformation administrative** | D1-D6 | D_SCORE | H1, H2, H3 (VD) |
| **Gouvernance numérique** | I1-I5 | I_SCORE | H3 |
| **Besoins prioritaires** | H1-H6 | Rangs | Q1 / OS1 |

---

## PLAN D'ANALYSE PAR HYPOTHÈSE

| Hypothèse | VI | VM | VD | Test | Logiciel |
|:----------|:---|:---|:---|:-----|:---------|
| **H1** | Type de pratique (C vs D) | -- | C_SCORE vs D_SCORE | Test t apparié / Wilcoxon | Python / Jamovi |
| **H2** | B_SCORE, E_SCORE, F_SCORE | -- | C_SCORE + D_SCORE | Régression hiérarchique | Python / Jamovi |
| **H3** | F_SCORE + E_SCORE | G_USE_SCORE (appropriation) | C_SCORE + D_SCORE | Médiation modèle 4 | Python / Jamovi |

---

## SEUILS ET CRITÈRES DE QUALITÉ

| Critère | Seuil | Référence |
|:--------|:------|:----------|
| Alpha de Cronbach | α >= 0.70 | Tashakkori & Teddlie (2010) |
| Alpha satisfaisant | α >= 0.80 | -- |
| Alpha-if-item-deleted | Décision documentée | -- |
| Corrélations inter-échelles | Validité convergente et discriminante | -- |
| Significativité | p < 0.05 | -- |
| Bootstrap médiation | IC 95%, 5000 rééchantillonnages | Hayes (2022) |
| Taille d'effet (Cohen) | d = 0.2 (petit), 0.5 (moyen), 0.8 (grand) | Cohen (1988) |
| Pondération | Analyses principales en versions pondérée et non pondérée | Plan d'analyse |
| Saturation qualitative | Minimum 25 entretiens exploitables + matrice de saturation | Plan qualitatif |
| Accord inter-codeurs | Kappa de Cohen ou coefficient équivalent sur 20 % du corpus | Plan qualitatif |
| KMO (si AFE) | >= 0.60 | -- |
| AFE | Si n >= 200, rotation Varimax ou Promax | -- |
| Données manquantes max | < 5% par variable | -- |
| Questionnaires exclus | > 20% items manquants | -- |

---

## GUIDE D'ENTRETIEN — CORRESPONDANCE THÉMATIQUE

| Thème entretien | Questions | Lien avec questionnaire | Lien avec hypothèse |
|:---------------|:----------|:----------------------|:-------------------|
| 1. Pratiques de travail et usages | Q1-Q3 | Sections C, D | H1 |
| 2. Difficultés et freins | Q4-Q6 | Sections B, E, F | H2 |
| 3. Besoins et attentes | Q7-Q9 | Section H | Q1 / OS1 |
| 4. Gouvernance et pilotage | Q10-Q12 | Sections F, I | H3 |
| 5. Perspectives et vision | Q13-Q14 | -- | Discussion |

---

## GRILLE D'OBSERVATION — CORRESPONDANCE

| Dimension observation | Critères | Lien avec questionnaire |
|:---------------------|:---------|:-----------------------|
| 1. Équipements et environnement | Ordinateurs, internet, logiciels, électricité | Section B |
| 2. Usages numériques observés | Inscriptions, notes, emplois du temps, communication | Sections C, D |
| 3. Interactions et coordination | Entraide, référent numérique, coexistence papier/numérique | Sections F, G, I |
