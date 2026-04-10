# Audit anti-IA : 06_chapitre6_terrain.md
**Mode** : detect

**Score IA** : 9/100 
(Faible risque de détection IA)

**Mots analysés** : 875
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| vocabulaire | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 2
- **low** ! : 0

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 14-18: longueurs [12, 9, 12, 11, 10]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [MED] VOCAB_notamment
- **Match** : `'notamment' : 2x (4.0‰)`
- **Contexte** : Sur 497 mots analysés
- **Suggestion** : Le mot 'notamment' apparaît 2 fois (4.0 pour mille). Un humain varie davantage ses connecteurs.
