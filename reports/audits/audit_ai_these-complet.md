# Audit anti-IA : manuscript/these-complet.md
**Mode** : detect

**Score IA** : 0/100 
(Faible risque de détection IA)

**Mots analysés** : 54225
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
- **Match** : `Phrases 712-716: longueurs [23, 25, 25, 24, 18]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [MED] C01_en_outre
- **Ligne** : 1277
- **Match** : `en outre`
- **Contexte** : ...de s'exprimer librement. Ils permettent en outre de relier directement les besoins expri...
- **Suggestion** : Varier : 'De plus', 'Ajoutons que', ou supprimer si le lien est évident
