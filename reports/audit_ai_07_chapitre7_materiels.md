# Audit anti-IA : 07_chapitre7_materiels.md
**Mode** : rewrite

**Score IA** : 4/100 
(Faible risque de détection IA)

**Mots analysés** : 974
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| verbes | 1 |
| conclusions | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 0
- **low** ! : 2

## Détails des détections

### 1. [LOW] C07_souligner
- **Ligne** : 101
- **Match** : `soulignent l'importance`
- **Contexte** : ...rait voir changer. @paille_analyse_2016 soulignent l'importance de cette posture d'écoute dans l'entret...
- **Suggestion** : Surutilisé par les IA. Varier avec 'insiste sur', 'fait valoir', 'note'

### 2. [LOW] C06_chapitre_suivant
- **Ligne** : 144
- **Match** : `Le chapitre suivant décrit`
- **Contexte** : ...et ce que les acteurs font réellement.  Le chapitre suivant décrit les méthodes de collecte et d'analyse d...
- **Suggestion** : Transition mécanique. Acceptable en thèse mais vérifier la formulation
