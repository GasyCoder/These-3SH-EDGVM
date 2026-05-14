# Audit anti-IA : 10_chapitre10_pratiques_numeriques.md
**Mode** : detect

**Score IA** : 2/100 
(Faible risque de détection IA)

**Mots analysés** : 914
**Problèmes détectés** : 1

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| connecteurs | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 0
- **low** ! : 1

## Détails des détections

### 1. [LOW] C01_neanmoins
- **Ligne** : 133
- **Match** : `néanmoins`
- **Contexte** : ...ce ou par l'établissement. Elles posent néanmoins une question de souveraineté et de conf...
- **Suggestion** : Acceptable mais vérifier qu'il n'est pas systématique. Alterner avec 'mais', 'pourtant', 'cependant'
