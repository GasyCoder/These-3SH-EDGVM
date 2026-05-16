# Audit anti-IA : manuscript/14_conclusion_generale.md
**Mode** : detect

**Score IA** : 1/100 
(Faible risque de détection IA)

**Mots analysés** : 4594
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
- **Match** : `Phrases 140-144: longueurs [25, 23, 23, 20, 27]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
