# Audit anti-IA : 03_chapitre3_cadres_theoriques.md
**Mode** : detect

**Score IA** : 2/100 
(Faible risque de détection IA)

**Mots analysés** : 2553
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| adverbes | 1 |
| connecteurs | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 1

## Détails des détections

### 1. [LOW] C03_particulierement
- **Ligne** : 23
- **Match** : `particulièrement`
- **Contexte** : ...tructure rend le pilotage du changement particulièrement délicat : on ne peut pas imposer le num...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 2. [MED] C01_par_ailleurs
- **Ligne** : 67
- **Match** : `par ailleurs`
- **Contexte** : ...ques dans l'enseignement supérieur sont par ailleurs documentées de manière récente, un méti...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer
