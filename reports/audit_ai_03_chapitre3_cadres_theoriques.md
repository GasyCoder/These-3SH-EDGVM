# Audit anti-IA : 03_chapitre3_cadres_theoriques.md
**Mode** : detect

**Score IA** : 1/100 
(Faible risque de détection IA)

**Mots analysés** : 2371
**Problèmes détectés** : 1

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| adverbes | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 0
- **low** ! : 1

## Détails des détections

### 1. [LOW] C03_particulierement
- **Ligne** : 23
- **Match** : `particulièrement`
- **Contexte** : ...tructure rend le pilotage du changement particulièrement délicat : on ne peut pas imposer le num...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique
