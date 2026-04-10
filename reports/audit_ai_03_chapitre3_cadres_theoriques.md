# Audit anti-IA : 03_chapitre3_cadres_theoriques.md
**Mode** : rewrite

**Score IA** : 4/100 
(Faible risque de détection IA)

**Mots analysés** : 2208
**Problèmes détectés** : 3

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| adverbes | 1 |
| verbes | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 2

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 38-42: longueurs [15, 18, 20, 20, 22]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C03_particulierement
- **Ligne** : 23
- **Match** : `particulièrement`
- **Contexte** : ...tructure rend le pilotage du changement particulièrement délicat : on ne peut pas imposer le num...
- **Suggestion** : Vérifier la fréquence. Acceptable si ponctuel, tic si systématique

### 3. [LOW] C07_souligner
- **Ligne** : 39
- **Match** : `souligne que`
- **Contexte** : ...tidien.  Kotter [-@kotter_leading_1996] souligne que tout changement organisationnel réussi ...
- **Suggestion** : Surutilisé par les IA. Varier avec 'insiste sur', 'fait valoir', 'note'
