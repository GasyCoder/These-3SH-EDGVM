# Audit anti-IA : manuscript/11_chapitre11_analyses_hypotheses.md
**Mode** : detect

**Score IA** : 3/100 
(Faible risque de détection IA)

**Mots analysés** : 1299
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
- **Match** : `Phrases 12-16: longueurs [22, 19, 17, 22, 17]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
