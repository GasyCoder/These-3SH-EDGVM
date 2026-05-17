# Audit anti-IA : manuscript/07_chapitre7_materiels.md
**Mode** : detect

**Score IA** : 2/100 
(Faible risque de détection IA)

**Mots analysés** : 1954
**Problèmes détectés** : 1

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 0

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 54-58: longueurs [21, 27, 27, 22, 25]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
