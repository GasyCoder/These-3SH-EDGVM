# Audit anti-IA : build/filled_provisoire/these-complet-provisoire.md
**Mode** : detect

**Score IA** : 0/100 
(Faible risque de détection IA)

**Mots analysés** : 52648
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| structure | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 1

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 997-1001: longueurs [21, 27, 27, 22, 25]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C04_dune_part_dautre_part
- **Ligne** : 169
- **Match** : `d'une part, entre dotation matérielle et appropriation par les acteurs d'autre part`
- **Contexte** : ...stitutionnelles et pratiques effectives d'une part, entre dotation matérielle et appropriation par les acteurs d'autre part, fonde la question de recherche dévelop...
- **Suggestion** : Acceptable si naturel. Vérifier que ce n'est pas systématique
