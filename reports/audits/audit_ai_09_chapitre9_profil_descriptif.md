# Audit anti-IA : manuscript/09_chapitre9_profil_descriptif.md
**Mode** : detect

**Score IA** : 10/100 
(Faible risque de détection IA)

**Mots analysés** : 782
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| connecteurs | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 2
- **low** ! : 0

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 20-24: longueurs [14, 12, 10, 14, 12]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [MED] C01_par_ailleurs
- **Ligne** : 11
- **Match** : `par ailleurs`
- **Contexte** : ... Les questionnaires trop incomplets ont par ailleurs été exclus afin de préserver la qualité...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer
