# Audit anti-IA : 01_chapitre1_etat_art.md
**Mode** : rewrite

**Score IA** : 8/100 
(Faible risque de détection IA)

**Mots analysés** : 2109
**Problèmes détectés** : 5
**Corrections appliquées** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| metaphores | 2 |
| structure_stat | 1 |
| structure | 1 |
| verbes | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 3
- **low** ! : 2

## Corrections appliquées

| # | Règle | Ligne | Avant | Après |
|:-:|:------|:-----:|:------|:------|
| 1 | C05_levier | 67 | `levier de` | `moyen de` |
| 2 | C05_ecosystem | 33 | `écosystème numérique` | `environnement numérique` |

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 26-30: longueurs [19, 26, 25, 20, 22]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C04_dune_part_dautre_part
- **Ligne** : 25
- **Match** : `d'une part, et les systèmes d'évaluation et de suivi des parcours, d'autre part`
- **Contexte** : ... d'enseignement à distance et hybrides, d'une part, et les systèmes d'évaluation et de suivi des parcours, d'autre part.  ### 1.2.1 Enseignement à distance et ...
- **Suggestion** : Acceptable si naturel. Vérifier que ce n'est pas systématique

### 3. [MED] C05_ecosystem
- **Ligne** : 33
- **Match** : `écosystème numérique`
- **Contexte** : ...antsoa_ecosysteme_nodate] proposent un "écosystème numérique adaptatif" pour la DFOAD, reconnaissant...
- **Suggestion** : Buzzword IA. Préférer 'environnement', 'infrastructure', 'dispositif'

### 4. [LOW] C07_souligner
- **Ligne** : 53
- **Match** : `soulignent que`
- **Contexte** : ...apier" dans l'enseignement supérieur et soulignent que la transition est autant organisationne...
- **Suggestion** : Surutilisé par les IA. Varier avec 'insiste sur', 'fait valoir', 'note'

### 5. [MED] C05_levier
- **Ligne** : 67
- **Match** : `levier de`
- **Contexte** : ... intégrant la dimension numérique comme levier de transparence. La question qui se pose e...
- **Suggestion** : Métaphore IA fréquente. Dire 'moyen', 'outil', 'facteur'
