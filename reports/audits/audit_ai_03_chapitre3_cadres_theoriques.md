# Audit anti-IA : manuscript/03_chapitre3_cadres_theoriques.md
**Mode** : detect

**Score IA** : 2/100 
(Faible risque de détection IA)

**Mots analysés** : 3453
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| metaphores | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 2
- **low** ! : 0

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 53-57: longueurs [22, 27, 25, 30, 25]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [MED] C05_au_coeur
- **Ligne** : 31
- **Match** : `au cœur de`
- **Contexte** : ...en [-@de_haes_exploratory_2009] placent au cœur de la gouvernance des systèmes d'informati...
- **Suggestion** : Métaphore surutilisée par les IA. Reformuler : 'central dans', 'essentiel pour'
