# Audit anti-IA : filled_provisoire/11_chapitre11_analyses_hypotheses.md
**Mode** : detect

**Score IA** : 3/100 
(Faible risque de détection IA)

**Mots analysés** : 1371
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
- **Match** : `Phrases 17-21: longueurs [17, 14, 16, 21, 17]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
