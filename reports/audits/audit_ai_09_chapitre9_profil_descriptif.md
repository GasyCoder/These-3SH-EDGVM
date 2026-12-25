# Audit anti-IA : manuscript/09_chapitre9_profil_descriptif.md
**Mode** : detect

**Score IA** : 4/100 
(Faible risque de détection IA)

**Mots analysés** : 1385
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| conclusions | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 1

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 46-50: longueurs [21, 18, 20, 16, 16]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C06_chapitre_suivant
- **Ligne** : 270
- **Match** : `Le chapitre suivant examine`
- **Contexte** : ...'usage et son encadrement. {{COM_T30}}  Le chapitre suivant examine les pratiques numériques tâche par tâch...
- **Suggestion** : Transition mécanique. Acceptable en thèse mais vérifier la formulation
