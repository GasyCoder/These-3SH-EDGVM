# Audit anti-IA : manuscript/these-complet.md
**Mode** : detect

**Score IA** : 0/100 
(Faible risque de détection IA)

**Mots analysés** : 53242
**Problèmes détectés** : 3

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| structure | 1 |
| connecteurs | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 2
- **low** ! : 1

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 994-998: longueurs [21, 27, 27, 22, 25]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C04_dune_part_dautre_part
- **Ligne** : 171
- **Match** : `d'une part, entre dotation matérielle et appropriation par les acteurs d'autre part`
- **Contexte** : ...stitutionnelles et pratiques effectives d'une part, entre dotation matérielle et appropriation par les acteurs d'autre part, fonde la question de recherche dévelop...
- **Suggestion** : Acceptable si naturel. Vérifier que ce n'est pas systématique

### 3. [MED] C01_en_outre
- **Ligne** : 1282
- **Match** : `en outre`
- **Contexte** : ...de s'exprimer librement. Ils permettent en outre de relier directement les besoins expri...
- **Suggestion** : Varier : 'De plus', 'Ajoutons que', ou supprimer si le lien est évident
