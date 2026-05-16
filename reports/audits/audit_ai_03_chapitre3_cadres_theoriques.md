# Audit anti-IA : 03_chapitre3_cadres_theoriques.md
**Mode** : detect

**Score IA** : 1/100 
(Faible risque de détection IA)

**Mots analysés** : 2944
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
- **Match** : `Phrases 40-44: longueurs [22, 27, 25, 30, 25]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
