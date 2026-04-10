# Audit anti-IA : 08_chapitre8_methodes.md
**Mode** : rewrite

**Score IA** : 1/100 
(Faible risque de détection IA)

**Mots analysés** : 3178
**Problèmes détectés** : 1
**Corrections appliquées** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 0

## Corrections appliquées

| # | Règle | Ligne | Avant | Après |
|:-:|:------|:-----:|:------|:------|
| 1 | C07_reveler | 100 | `révèle` | `montre` |
| 2 | C07_reveler | 229 | `révèlent` | `montre` |

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 86-90: longueurs [19, 21, 19, 22, 21]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
