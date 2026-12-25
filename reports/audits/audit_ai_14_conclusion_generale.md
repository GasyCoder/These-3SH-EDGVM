# Audit anti-IA : manuscript/14_conclusion_generale.md
**Mode** : detect

**Score IA** : 4/100 
(Faible risque de détection IA)

**Mots analysés** : 1035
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
- **Match** : `Phrases 28-32: longueurs [22, 24, 26, 18, 24]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
