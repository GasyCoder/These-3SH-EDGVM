# Audit anti-IA : manuscript/08_chapitre8_methodes.md
**Mode** : detect

**Score IA** : 1/100 
(Faible risque de détection IA)

**Mots analysés** : 7541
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
- **Match** : `Phrases 150-154: longueurs [24, 19, 24, 18, 24]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
