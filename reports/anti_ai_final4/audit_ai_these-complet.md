# Audit anti-IA : filled_provisoire/these-complet.md
**Mode** : detect

**Score IA** : 0/100 
(Faible risque de détection IA)

**Mots analysés** : 43677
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
- **Match** : `Phrases 1098-1102: longueurs [22, 17, 19, 15, 20]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
