# GUIDE DE REMPLISSAGE DES DONNÉES ET DES RÉSULTATS

Ce guide décrit le workflow complet pour passer de la **collecte des questionnaires** au **remplissage automatique des chapitres 9 à 12** de la thèse.

---

## VUE D'ENSEMBLE

### Voie A — Tout Python (recommandée, rapide)

```
  [Questionnaires papier]
          ↓
  [saisie_questionnaires.xlsx] ← saisie avec questions visibles
          ↓
  [analyse_from_xlsx.py --fill] ← UNE SEULE COMMANDE
          ↓
  [Chapitres 9-12 remplis automatiquement]
          ↓
  [build_docx.sh] ──────────── compilation Word
```

**Une seule commande après la saisie Excel** :
```bash
python3 scripts/analyse_from_xlsx.py --fill
```
Le script calcule toutes les statistiques (descriptifs, Cronbach, ANOVA,
régressions hiérarchiques, médiations PROCESS modèle 4) directement depuis
le xlsx et remplit les chapitres 9-12. **SPSS n'est plus nécessaire.**

### Voie B — SPSS classique (optionnelle, pour reproductibilité)

```
  [Questionnaires papier]
          ↓
  [data_template.csv] ←───── saisie manuelle ou import Google Forms
          ↓
  [SPSS / PSPP / Jamovi] ← import CSV + dictionnaire
          ↓
  [analyse_spss.sps] ←────── exécution de la syntaxe
          ↓
  [Sortie SPSS] ──────────── fréquences, descriptifs, tests, régressions
          ↓
  [results.yaml] ←────────── report manuel des valeurs
          ↓
  [fill_placeholders.py] ─── injection dans les .md
          ↓
  [Chapitres 9-12 remplis]
          ↓
  [build_docx.sh] ────────── compilation Word
```

---

## ÉTAPE 1 : COLLECTE DES DONNÉES

Plusieurs options pour la collecte :

### Option A — Papier puis saisie manuelle dans Excel (recommandé)

Un classeur Excel pré-formaté est disponible : **`saisie_questionnaires.xlsx`**.

Il contient :
- Une feuille **Saisie** avec, pour chaque colonne, le code (A1, B2...) et la **question complète en français** visible pendant la saisie
- Des **listes déroulantes** (1-5 pour Likert, 1-6 pour rangs, UMG/COMP pour ETAB...) qui empêchent les erreurs
- Les **couleurs par section** (A=sociodémo, B=infrastructure, C=pédago, ...)
- Une feuille **Codebook** avec toutes les modalités
- Une feuille **Instructions** qui rappelle les règles de saisie

Workflow :
1. Imprimer le `QUESTIONNAIRE D'ENQUÊTE.pdf`
2. Distribuer aux répondants, récupérer les questionnaires remplis
3. Ouvrir `data_collection/saisie_questionnaires.xlsx`
4. Saisir chaque questionnaire (1 ligne = 1 répondant) — les questions sont visibles au-dessus de chaque colonne
5. Une fois terminé : **Fichier > Enregistrer sous > CSV UTF-8** → écraser `data_template.csv`
6. Continuer avec l'étape 3 (import SPSS)

> Le fichier Excel est regénérable via : `python3 scripts/build_saisie_xlsx.py`

### Option A-bis — Saisie directe dans le CSV
1. Imprimer le `QUESTIONNAIRE D'ENQUÊTE.pdf`
2. Distribuer aux répondants
3. Saisir chaque questionnaire directement dans `data_template.csv` (sans questions visibles — se référer au `codebook_variables.md`)

### Option B — Google Forms
1. Créer un formulaire Google Forms reproduisant le questionnaire
2. Exporter la réponse en CSV
3. Renommer les colonnes pour qu'elles correspondent à `data_template.csv`

### Option C — KoboToolbox / LimeSurvey
1. Créer le formulaire en ligne
2. Exporter en CSV avec les codes SPSS (A1, A2, B1, ...)

**Conseil** : garder un `ID` unique par questionnaire pour le suivi des exclusions.

---

## ÉTAPE 2 : SAISIE DES DONNÉES

Dans `data_template.csv`, chaque **ligne = 1 questionnaire**. Chaque **colonne = 1 variable**.

### Règles de saisie

| Type de variable | Exemple | Valeurs acceptées |
|:--|:--|:--|
| Sexe (A1) | `1` ou `2` | 1=M, 2=F |
| Age (A2) | `1` à `4` | 1=<30, 2=30-39, 3=40-49, 4=50+ |
| Catégorie (A3) | `1` à `5` | voir codebook |
| Établissement (A4) | `FM` | texte (FM, FSTE, IUGM, ...) |
| Likert (B-G, I) | `1` à `5` | 1=Pas du tout d'accord → 5=Tout à fait |
| Rangs (H1-H6) | `1` à `6` | 1=le plus prioritaire |
| Commentaires (J1, J2) | texte libre | entre guillemets si virgule |
| Valeur manquante | `9` (Likert) ou vide | -- |

### Exemple de ligne remplie

```csv
ID,ETAB,A1,A2,A3,A4,A5,A6,B1,B2,B3,...,J1,J2
42,UMG,1,3,1,FM,2,3,4,2,3,...,"Pas de Wi-Fi","Formation"
```

---

## ÉTAPE 3A (Voie A) : ANALYSE AUTOMATIQUE EN PYTHON

Si vous avez saisi dans `saisie_questionnaires.xlsx`, vous pouvez sauter
entièrement les étapes SPSS et exécuter directement :

```bash
python3 scripts/analyse_from_xlsx.py --fill
```

Ce qui est calculé automatiquement :

| Analyse | Détail |
|:--|:--|
| Fréquences sociodémo | A1, A2, A3, A5, A6 → effectifs et pourcentages |
| Descriptifs items | B, C, D, E, F, G, I → moyenne, écart-type, % d'accord (4-5) |
| Scores composites | B_SCORE, C_SCORE, ..., G_USE_SCORE, I_SCORE |
| Alpha de Cronbach | Pour chaque échelle (7 alphas) |
| Moyennes par catégorie | A3 (ENS, PATS, RESP, AUT), A4 (FM, FSTE, IUGM, ...) |
| Comparaison UMG vs COMP | Moyennes par groupe |
| **H1** : t-test apparié | C_SCORE vs D_SCORE, d de Cohen |
| Corrélations | Matrice Pearson B-C-D-E-F-G-I |
| Diagnostic normalité | Kolmogorov-Smirnov, Durbin-Watson, VIF |
| **H2** : régressions hiérarchiques | 4 blocs sur C_SCORE et D_SCORE |
| **H3** : médiations | Modèle 4 PROCESS avec bootstrap 2000 |
| Rangs moyens besoins | H1-H6 classés |

**Environ 460 placeholders sont calculés** ; les 80-100 restants sont
qualitatifs (verbatims, interprétations, commentaires) et doivent être
rédigés manuellement dans `results.yaml`.

### Options

```bash
# Générer results.yaml sans modifier les chapitres
python3 scripts/analyse_from_xlsx.py

# Voir un extrait des valeurs calculées
python3 scripts/analyse_from_xlsx.py --show

# Pipeline complet : calcul + injection in-place dans chap. 9-12
python3 scripts/analyse_from_xlsx.py --fill

# Utiliser un autre fichier xlsx
python3 scripts/analyse_from_xlsx.py --xlsx data_collection/autre.xlsx
```

### Dépendances Python

```bash
pip install pandas numpy scipy statsmodels openpyxl pyyaml
```

> Si vous utilisez la voie A, vous pouvez ignorer les étapes 3, 4 et 5 et
> passer directement à l'étape 6.

---

## ÉTAPE 3 (Voie B) : IMPORT DANS SPSS

### Méthode A — Import direct du CSV

1. SPSS → **Fichier > Ouvrir > Données** → sélectionner `data_template.csv`
2. Assistant d'importation :
   - Séparateur : virgule
   - Première ligne : noms de variables
   - Encodage : UTF-8
3. Vérifier les types dans la vue **Variables** (en bas de l'éditeur)

### Méthode B — Import via `variables_dictionary.csv`

Pour un import propre avec étiquettes et modalités, exécuter d'abord cette syntaxe SPSS :

```spss
GET DATA /TYPE=TXT
  /FILE='data_collection/data_template.csv'
  /DELCASE=LINE
  /DELIMITERS=","
  /QUALIFIER='"'
  /ARRANGEMENT=DELIMITED
  /FIRSTCASE=2
  /IMPORTCASE=ALL
  /VARIABLES=
    ID F4.0
    ETAB A8
    A1 F1.0
    A2 F1.0
    ...
```

Puis lancer `analyse_spss.sps` qui pose automatiquement les étiquettes.

### Alternative : PSPP (gratuit)

PSPP lit la même syntaxe SPSS (à 95 %). Les macros PROCESS ne fonctionnent **pas** dans PSPP → utiliser R ou Jamovi pour la médiation.

### Alternative : Jamovi (gratuit)

Jamovi importe directement le CSV. Il fournit :
- Descriptifs automatiques
- Fiabilité (Cronbach)
- ANOVA, régression
- Médiation via module `medmod`

---

## ÉTAPE 4 : EXÉCUTION DE L'ANALYSE

### Dans SPSS v.26

1. **Fichier > Ouvrir > Syntaxe** → `analyse_spss.sps`
2. **Sélectionner tout** (Ctrl+A)
3. **Exécuter** (Ctrl+R ou F5)
4. Sortie générée dans le **Visualiseur** SPSS
5. Exporter : **Fichier > Exporter** → PDF ou Word

### Avec la macro PROCESS pour H3

La médiation nécessite la macro **PROCESS** de Hayes :
1. Télécharger sur https://www.processmacro.org
2. Charger : `INCLUDE 'C:\process\process.sps'.`
3. La syntaxe `analyse_spss.sps` contient déjà les 4 appels PROCESS

---

## ÉTAPE 5 : REPORT DES RÉSULTATS DANS YAML

### Copier le template

```bash
cp data_collection/results_template.yaml data_collection/results.yaml
```

### Remplir les valeurs

Ouvrir `data_collection/results.yaml` et reporter chaque valeur depuis la sortie SPSS :

```yaml
# ECHANTILLON
N_TOTAL: "312"
N_UMG: "247"
N_COMP: "65"
N_VALIDE: "298"
TAUX_EXPLOIT: "95,5"

# SECTION A - Sociodemographie (Tableau 21)
A1_M_N: "178"
A1_M_PCT: "72,1"
A1_F_N: "69"
A1_F_PCT: "27,9"
...

# SCORES COMPOSITES (Tableau 26)
B_MOY: "2,84"
B_ET: "0,91"
C_MOY: "3,12"
C_ET: "0,87"
...

# H1 - Test t apparie
DIFF_H1: "+0,28"
TEST_H1: "t apparie"
STAT_H1: "t(246) = 4,21"
P_H1: "< 0,001"
D_H1: "0,38"
COMMENTAIRE_H1: "La gestion pedagogique presente un score significativement superieur..."
```

### Conventions

| Type | Format | Exemple |
|:--|:--|:--|
| Nombre entier | `"247"` | Effectif |
| Décimale | `"2,84"` | Moyenne |
| Pourcentage | `"27,9"` (sans %) | Le % est dans le tableau |
| p-value | `"< 0,001"` ou `"0,023"` | -- |
| IC 95% | `"1,23"` et `"2,45"` séparément | ICA_LO_C et ICA_HI_C |
| Texte | `"Valide"` ou texte libre | Interprétations |
| Verbatim | `"Ici on travaille encore avec du papier."` | Entre guillemets |
| Placeholder vide | `""` | Si pas de donnée |

**ATTENTION** : utiliser la **virgule** française comme séparateur décimal (pas le point).

---

## ÉTAPE 6 : INJECTION DANS LES CHAPITRES

### Vérification avant remplissage

```bash
python3 scripts/fill_placeholders.py data_collection/results.yaml --check
```

Cela liste les placeholders non encore renseignés sans rien écrire.

### Remplissage dans un dossier `filled/`

```bash
python3 scripts/fill_placeholders.py data_collection/results.yaml
```

Les chapitres 9-12 remplis sont écrits dans `filled/`. Les fichiers sources restent intacts.

### Remplissage in-place (écrase les sources)

```bash
python3 scripts/fill_placeholders.py data_collection/results.yaml --in-place
```

**ATTENTION** : irréversible. Faire un commit Git avant.

### Remplissage d'un seul fichier

```bash
python3 scripts/fill_placeholders.py data_collection/results.yaml \
    --target 09_chapitre9_profil_descriptif.md
```

---

## ÉTAPE 7 : COMPILATION FINALE

Une fois les chapitres remplis, régénérer les docx :

```bash
bash scripts/build_docx.sh all
```

Les fichiers sont dans `data_private/word_docs/`.

---

## CHECKLIST COMPLÈTE — Voie A (Python, recommandée)

- [ ] Questionnaires collectés (cible : ~250 UMG + ~65 comparatives)
- [ ] Données saisies dans `saisie_questionnaires.xlsx`
- [ ] `python3 scripts/analyse_from_xlsx.py --show` exécuté sans erreur
- [ ] Éléments qualitatifs (verbatims, interprétations) complétés dans `results.yaml`
- [ ] `python3 scripts/analyse_from_xlsx.py --fill` lancé
- [ ] `fill_placeholders.py --check` : 0 manquant
- [ ] Remplacement des figures placeholders par les vraies figures
- [ ] Compilation `build_docx.sh all`
- [ ] Audit IA `audit_ai_fr.py --all`
- [ ] Relecture manuelle

## CHECKLIST COMPLÈTE — Voie B (SPSS)

- [ ] Questionnaires collectés
- [ ] Données saisies dans `data_template.csv`
- [ ] Questionnaires invalides (>20% manquants) exclus
- [ ] Données importées dans SPSS
- [ ] Syntaxe `analyse_spss.sps` exécutée sans erreur
- [ ] Macro PROCESS chargée (pour H3)
- [ ] Résultats reportés dans `results.yaml`
- [ ] Vérification `fill_placeholders.py --check` : 0 manquant
- [ ] Injection `fill_placeholders.py --in-place`
- [ ] Remplacement des figures placeholders par les vraies figures SPSS
- [ ] Compilation `build_docx.sh all`
- [ ] Audit IA `audit_ai_fr.py --all`
- [ ] Relecture manuelle

---

## DÉPANNAGE

### Le CSV ne s'importe pas correctement dans SPSS
- Vérifier l'encodage UTF-8
- Vérifier que les décimales sont des **points** (pas virgules) dans le CSV
- Vérifier que les commentaires libres sont entre guillemets

### Erreur "PROCESS non reconnu"
- Télécharger PROCESS v4.x sur https://www.processmacro.org
- Charger avec `INCLUDE 'chemin/process.sps'.` avant d'appeler `PROCESS`

### Placeholders non remplacés
- Vérifier la casse (les placeholders sont en MAJUSCULES)
- Vérifier qu'il n'y a pas d'espace dans le nom
- Lancer `--check` pour voir lesquels manquent

### Virgule vs point décimal
- SPSS peut afficher les décimales avec virgule OU point selon la locale
- Garder la **virgule française** dans `results.yaml` pour le rendu final
- Dans le CSV de données brutes, utiliser le **point** (standard international)

---

## RÉFÉRENCES INTERNES

- Questionnaire : `data_private/pdfs/QUESTIONNAIRE D'ENQUÊTE.pdf`
- Codebook : `codebook_variables.md`
- Plan d'analyse : chapitre 8 (méthodes)
- Hypothèses : chapitre 4
