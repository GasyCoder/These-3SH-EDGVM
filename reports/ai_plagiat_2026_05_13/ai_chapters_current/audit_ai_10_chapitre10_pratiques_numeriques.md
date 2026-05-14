# Audit anti-IA : filled_provisoire/10_chapitre10_pratiques_numeriques.md
**Mode** : detect

**Score IA** : 5/100 
(Faible risque de détection IA)

**Mots analysés** : 1208
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| connecteurs | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 1

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 28-32: longueurs [20, 14, 17, 16, 15]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C01_neanmoins
- **Ligne** : 131
- **Match** : `néanmoins`
- **Contexte** : ...ce ou par l'établissement. Elles posent néanmoins une question de souveraineté et de conf...
- **Suggestion** : Acceptable mais vérifier qu'il n'est pas systématique. Alterner avec 'mais', 'pourtant', 'cependant'
