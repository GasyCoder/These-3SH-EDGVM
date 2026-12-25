# Audit anti-IA : manuscript/08_chapitre8_methodes.md
**Mode** : detect

**Score IA** : 0/100 
(Faible risque de détection IA)

**Mots analysés** : 8795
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
- **Match** : `Phrases 88-92: longueurs [14, 15, 18, 13, 15]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.
