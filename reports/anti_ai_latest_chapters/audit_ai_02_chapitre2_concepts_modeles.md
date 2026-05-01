# Audit anti-IA : 02_chapitre2_concepts_modeles.md
**Mode** : detect

**Score IA** : 5/100 
(Faible risque de détection IA)

**Mots analysés** : 3204
**Problèmes détectés** : 6

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| adverbes | 2 |
| verbes | 2 |
| structure_stat | 1 |
| connecteurs | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 2
- **low** ! : 4

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 129-133: longueurs [17, 17, 15, 15, 18]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C03_particulierement
- **Ligne** : 17
- **Match** : `particulièrement`
- **Contexte** : ... Cette distinction en trois niveaux est particulièrement éclairante pour les universités malgach...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 3. [LOW] C07_souligner
- **Ligne** : 21
- **Match** : `soulignent que`
- **Contexte** : ...ld et al. [-@fitzgerald_embracing_2014] soulignent que la transformation numérique est devenue...
- **Suggestion** : Surutilisé par les IA. Varier avec 'insiste sur', 'fait valoir', 'note'

### 4. [LOW] C07_souligner
- **Ligne** : 37
- **Match** : `souligne l'importance`
- **Contexte** : ... sous l'angle économique et managérial, souligne l'importance des instruments de pilotage partagés en...
- **Suggestion** : Surutilisé par les IA. Varier avec 'insiste sur', 'fait valoir', 'note'

### 5. [MED] C01_par_ailleurs
- **Ligne** : 63
- **Match** : `par ailleurs`
- **Contexte** : ...es représentations du numérique varient par ailleurs selon les positions occupées dans l'ins...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer

### 6. [LOW] C03_particulierement
- **Ligne** : 67
- **Match** : `particulièrement`
- **Contexte** : ... organisationnels. Trois approches sont particulièrement pertinentes pour cette recherche : le T...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique
