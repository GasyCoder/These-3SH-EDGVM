# Audit anti-IA : 14_conclusion_generale.md
**Mode** : detect

**Score IA** : 2/100 
(Faible risque de détection IA)

**Mots analysés** : 4438
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| structure | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 2
- **low** ! : 0

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 136-140: longueurs [25, 23, 23, 20, 27]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [MED] C04_d_abord_ensuite_enfin
- **Ligne** : 31
- **Match** : `d'abord à une cartographie hiérarchisée des besoins, construite à partir des classements fournis par les répondants à la question H du questionnaire et destinée à éclairer les arbitrages institutionnels. Ils tiennent ensuite à la distinction, rendue visible par les chiffres, entre les services déjà engagés dans une dynamique d'appropriation et ceux qui n'ont pas encore commencé, distinction qui aide à comprendre la coexistence de routines numériques stabilisées et d'arrangements papier persistants. Ils tiennent enfin`
- **Contexte** : ...rendre.  Les apports pratiques tiennent d'abord à une cartographie hiérarchisée des besoins, construite à partir des classements fournis par les répondants à la question H du questionnaire et destinée à éclairer les arbitrages institutionnels. Ils tiennent ensuite à la distinction, rendue visible par les chiffres, entre les services déjà engagés dans une dynamique d'appropriation et ceux qui n'ont pas encore commencé, distinction qui aide à comprendre la coexistence de routines numériques stabilisées et d'arrangements papier persistants. Ils tiennent enfin à la reformulation de la fracture numér...
- **Suggestion** : Triade systématique. Vérifier que ce n'est pas une structure IA mécanique
