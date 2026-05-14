# Audit anti-IA : filled_provisoire/these-complet.md
**Mode** : detect

**Score IA** : 1/100 
(Faible risque de détection IA)

**Mots analysés** : 54463
**Problèmes détectés** : 8

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| connecteurs | 2 |
| adverbes | 2 |
| structure_stat | 1 |
| introductions | 1 |
| metaphores | 1 |
| structure | 1 |

## Résumé par sévérité

- **high** !!! : 1
- **medium** !! : 4
- **low** ! : 3

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 86-90: longueurs [19, 17, 15, 15, 18]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [HIGH] C09_dans_un_monde
- **Ligne** : 306
- **Match** : `dans un environnement où`
- **Contexte** : ...ons. Le Shadow AI prolonge le Shadow IT dans un environnement où les outils ne nécessitent plus d'instal...
- **Suggestion** : Introduction IA générique par excellence. Commencer par un fait précis

### 3. [MED] C05_au_coeur
- **Ligne** : 378
- **Match** : `au cœur de`
- **Contexte** : ...en [-@de_haes_exploratory_2009] placent au cœur de la gouvernance des systèmes d'informati...
- **Suggestion** : Métaphore surutilisée par les IA. Reformuler : 'central dans', 'essentiel pour'

### 4. [MED] C01_par_ailleurs
- **Ligne** : 1263
- **Match** : `par ailleurs`
- **Contexte** : ... Les questionnaires trop incomplets ont par ailleurs été exclus afin de préserver la qualité...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 5. [LOW] C03_particulierement
- **Ligne** : 1265
- **Match** : `particulièrement`
- **Contexte** : ...ativité nationale. Cette précision vaut particulièrement pour les 30 réponses issues des univers...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 6. [LOW] C01_neanmoins
- **Ligne** : 1561
- **Match** : `néanmoins`
- **Contexte** : ...ce ou par l'établissement. Elles posent néanmoins une question de souveraineté et de conf...
- **Suggestion** : Acceptable mais vérifier qu'il n'est pas systématique. Alterner avec 'mais', 'pourtant', 'cependant'

### 7. [LOW] C03_particulierement
- **Ligne** : 1893
- **Match** : `particulièrement`
- **Contexte** : ...propriation ; il en constitue une forme particulièrement visible lorsque les acteurs s'approprie...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 8. [MED] C04_d_abord_ensuite_enfin
- **Ligne** : 2071
- **Match** : `d'abord à une cartographie hiérarchisée des besoins, construite à partir des classements fournis par les répondants à la question H du questionnaire et destinée à éclairer les arbitrages institutionnels. Ils tiennent ensuite à la distinction, rendue visible par les chiffres, entre les services déjà engagés dans une dynamique d'appropriation et ceux qui n'ont pas encore commencé, distinction qui aide à comprendre la coexistence de routines numériques stabilisées et d'arrangements papier persistants. Ils tiennent enfin`
- **Contexte** : ...rendre.  Les apports pratiques tiennent d'abord à une cartographie hiérarchisée des besoins, construite à partir des classements fournis par les répondants à la question H du questionnaire et destinée à éclairer les arbitrages institutionnels. Ils tiennent ensuite à la distinction, rendue visible par les chiffres, entre les services déjà engagés dans une dynamique d'appropriation et ceux qui n'ont pas encore commencé, distinction qui aide à comprendre la coexistence de routines numériques stabilisées et d'arrangements papier persistants. Ils tiennent enfin à la reformulation de la fracture numér...
- **Suggestion** : Triade systématique. Vérifier que ce n'est pas une structure IA mécanique
