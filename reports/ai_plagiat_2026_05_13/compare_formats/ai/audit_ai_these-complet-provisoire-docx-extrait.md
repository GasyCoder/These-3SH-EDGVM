# Audit anti-IA : reports/ai_plagiat_2026_05_13/compare_formats/these-complet-provisoire-docx-extrait.txt
**Mode** : detect

**Score IA** : 0/100 
(Faible risque de détection IA)

**Mots analysés** : 65153
**Problèmes détectés** : 9

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| metaphores | 3 |
| connecteurs | 2 |
| adverbes | 2 |
| structure_stat | 1 |
| introductions | 1 |

## Résumé par sévérité

- **high** !!! : 1
- **medium** !! : 5
- **low** ! : 3

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 65-69: longueurs [27, 30, 28, 22, 32]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [HIGH] C09_dans_un_monde
- **Ligne** : 275
- **Match** : `dans un environnement où`
- **Contexte** : ...ons. Le Shadow AI prolonge le Shadow IT dans un environnement où les outils ne nécessitent plus d’instal...
- **Suggestion** : Introduction IA générique par excellence. Commencer par un fait précis

### 3. [MED] C05_au_coeur
- **Ligne** : 347
- **Match** : `au cœur de`
- **Contexte** : ...e Haes et Van Grembergen (2009) placent au cœur de la gouvernance des systèmes d’informati...
- **Suggestion** : Métaphore surutilisée par les IA. Reformuler : 'central dans', 'essentiel pour'

### 4. [MED] C01_par_ailleurs
- **Ligne** : 2271
- **Match** : `par ailleurs`
- **Contexte** : ... Les questionnaires trop incomplets ont par ailleurs été exclus afin de préserver la qualité...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 5. [LOW] C03_particulierement
- **Ligne** : 2273
- **Match** : `particulièrement`
- **Contexte** : ...ativité nationale. Cette précision vaut particulièrement pour les 30 réponses issues des univers...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 6. [LOW] C01_neanmoins
- **Ligne** : 3511
- **Match** : `néanmoins`
- **Contexte** : ...ce ou par l’établissement. Elles posent néanmoins une question de souveraineté et de conf...
- **Suggestion** : Acceptable mais vérifier qu'il n'est pas systématique. Alterner avec 'mais', 'pourtant', 'cependant'

### 7. [LOW] C03_particulierement
- **Ligne** : 4411
- **Match** : `particulièrement`
- **Contexte** : ...propriation ; il en constitue une forme particulièrement visible lorsque les acteurs s’approprie...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 8. [MED] C05_levier
- **Ligne** : 4899
- **Match** : `levier de`
- **Contexte** : ...026). La transformation numérique comme levier de performance pour les établissements d’e...
- **Suggestion** : Métaphore IA fréquente. Dire 'moyen', 'outil', 'facteur'

### 9. [MED] C05_ecosystem
- **Ligne** : 5067
- **Match** : `écosystème numérique`
- **Contexte** : ...ezantsoa, L. A., & Leaby, N. (n.d.). Un écosystème numérique adaptatif pour le développement du Disp...
- **Suggestion** : Buzzword IA. Préférer 'environnement', 'infrastructure', 'dispositif'
