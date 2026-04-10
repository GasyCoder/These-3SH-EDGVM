# Audit anti-IA : 05_chapitre5_epistemologie_design.md
**Mode** : rewrite

**Score IA** : 4/100 
(Faible risque de détection IA)

**Mots analysés** : 1371
**Problèmes détectés** : 2
**Corrections appliquées** : 1

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| conclusions | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 1

## Corrections appliquées

| # | Règle | Ligne | Avant | Après |
|:-:|:------|:-----:|:------|:------|
| 1 | C07_reveler | 21 | `révèlent` | `montre` |

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 73-77: longueurs [11, 13, 13, 13, 13]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C06_chapitre_suivant
- **Ligne** : 84
- **Match** : `Le chapitre suivant décrit`
- **Contexte** : ...revient en détail sur ces précautions.  Le chapitre suivant décrit le terrain, la population et les instru...
- **Suggestion** : Transition mécanique. Acceptable en thèse mais vérifier la formulation
