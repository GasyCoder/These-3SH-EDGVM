# Audit anti-IA : filled_provisoire/09_chapitre9_profil_descriptif.md
**Mode** : detect

**Score IA** : 6/100 
(Faible risque de détection IA)

**Mots analysés** : 1011
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| connecteurs | 1 |
| adverbes | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 1

## Détails des détections

### 1. [MED] C01_par_ailleurs
- **Ligne** : 11
- **Match** : `par ailleurs`
- **Contexte** : ... Les questionnaires trop incomplets ont par ailleurs été exclus afin de préserver la qualité...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 2. [LOW] C03_particulierement
- **Ligne** : 13
- **Match** : `particulièrement`
- **Contexte** : ...ativité nationale. Cette précision vaut particulièrement pour les 30 réponses issues des univers...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique
