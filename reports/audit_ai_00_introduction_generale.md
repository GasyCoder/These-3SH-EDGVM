# Audit anti-IA : 00_introduction_generale.md
**Mode** : detect

**Score IA** : 2/100 
(Faible risque de détection IA)

**Mots analysés** : 3716
**Problèmes détectés** : 3

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| connecteurs | 1 |
| adverbes | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 2

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 176-180: longueurs [31, 32, 37, 30, 34]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C01_neanmoins
- **Ligne** : 15
- **Match** : `néanmoins`
- **Contexte** : ...) sont bien documentés, et l'on observe néanmoins que certains pays parviennent à franchi...
- **Suggestion** : Acceptable mais vérifier qu'il n'est pas systématique. Alterner avec 'mais', 'pourtant', 'cependant'

### 3. [LOW] C03_particulierement
- **Ligne** : 25
- **Match** : `particulièrement`
- **Contexte** : ...à Madagascar, mais il y prend une forme particulièrement aiguë.  C'est dans cette configuration ...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique
