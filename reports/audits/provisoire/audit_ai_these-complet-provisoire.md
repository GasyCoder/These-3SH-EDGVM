# Audit anti-IA : build/filled_provisoire/these-complet-provisoire.md
**Mode** : detect

**Score IA** : 0/100 
(Faible risque de détection IA)

**Mots analysés** : 57029
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| connecteurs | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 2
- **low** ! : 0

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 1088-1092: longueurs [21, 27, 27, 22, 25]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [MED] C01_en_outre
- **Ligne** : 1285
- **Match** : `en outre`
- **Contexte** : ...de s'exprimer librement. Ils permettent en outre de relier directement les besoins expri...
- **Suggestion** : Varier : 'De plus', 'Ajoutons que', ou supprimer si le lien est évident
