# Audit anti-IA : 02_chapitre2_concepts_modeles.md
**Mode** : rewrite

**Score IA** : 4/100 
(Faible risque de détection IA)

**Mots analysés** : 2631
**Problèmes détectés** : 4

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| adverbes | 2 |
| structure_stat | 1 |
| verbes | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 3

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 107-111: longueurs [17, 17, 15, 15, 18]`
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

### 4. [LOW] C03_particulierement
- **Ligne** : 65
- **Match** : `particulièrement`
- **Contexte** : ... organisationnels. Trois approches sont particulièrement pertinentes pour cette recherche : le T...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique
