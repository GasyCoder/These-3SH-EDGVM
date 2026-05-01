# Audit anti-IA : 01_chapitre1_etat_art.md
**Mode** : detect

**Score IA** : 10/100 
(Faible risque de détection IA)

**Mots analysés** : 3239
**Problèmes détectés** : 10

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| connecteurs | 4 |
| metaphores | 2 |
| structure_stat | 1 |
| structure | 1 |
| verbes | 1 |
| adverbes | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 7
- **low** ! : 3

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 82-86: longueurs [25, 26, 20, 28, 24]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C04_dune_part_dautre_part
- **Ligne** : 27
- **Match** : `d'une part, et les systèmes d'évaluation et de suivi des parcours, d'autre part`
- **Contexte** : ... d'enseignement à distance et hybrides, d'une part, et les systèmes d'évaluation et de suivi des parcours, d'autre part.  ### 1.2.1 Enseignement à distance et ...
- **Suggestion** : Acceptable si naturel. Vérifier que ce n'est pas systématique

### 3. [MED] C01_par_ailleurs
- **Ligne** : 33
- **Match** : `par ailleurs`
- **Contexte** : ...tte en contexte universitaire se heurte par ailleurs à des résistances tenaces, nourries par...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 4. [MED] C01_par_ailleurs
- **Ligne** : 37
- **Match** : `par ailleurs`
- **Contexte** : ... pèsent sur la formation à distance ont par ailleurs été documentées dès la pandémie de 2020...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 5. [MED] C05_ecosystem
- **Ligne** : 37
- **Match** : `écosystème numérique`
- **Contexte** : ...anitra_michaella_enseignement_2024]. Un écosystème numérique adaptatif est proposé pour la DFOAD mal...
- **Suggestion** : Buzzword IA. Préférer 'environnement', 'infrastructure', 'dispositif'

### 6. [MED] C01_par_ailleurs
- **Ligne** : 39
- **Match** : `par ailleurs`
- **Contexte** : ...puyée sur des stratégies numériques est par ailleurs présentée comme une voie crédible pour ...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 7. [MED] C01_par_ailleurs
- **Ligne** : 41
- **Match** : `par ailleurs`
- **Contexte** : ... notion d'innovation pédagogique invite par ailleurs à distinguer les pratiques qui transfor...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 8. [LOW] C07_souligner
- **Ligne** : 59
- **Match** : `soulignent que`
- **Contexte** : ...apier" dans l'enseignement supérieur et soulignent que la transition est autant organisationne...
- **Suggestion** : Surutilisé par les IA. Varier avec 'insiste sur', 'fait valoir', 'note'

### 9. [MED] C05_levier
- **Ligne** : 73
- **Match** : `levier de`
- **Contexte** : ... intégrant la dimension numérique comme levier de transparence. La question qui se pose e...
- **Suggestion** : Métaphore IA fréquente. Dire 'moyen', 'outil', 'facteur'

### 10. [LOW] C03_particulierement
- **Ligne** : 103
- **Match** : `particulièrement`
- **Contexte** : ...derson_strategic_1993] offre une grille particulièrement utile pour lire les décalages entre str...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique
