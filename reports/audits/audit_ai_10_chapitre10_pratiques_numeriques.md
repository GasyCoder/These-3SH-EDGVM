# Audit anti-IA : manuscript/10_chapitre10_pratiques_numeriques.md
**Mode** : detect

**Score IA** : 3/100 
(Faible risque de détection IA)

**Mots analysés** : 1379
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
- **Match** : `Phrases 6-10: longueurs [17, 22, 23, 22, 20]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
