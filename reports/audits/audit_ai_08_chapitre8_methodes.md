# Audit anti-IA : manuscript/08_chapitre8_methodes.md
**Mode** : detect

**Score IA** : 1/100 
(Faible risque de détection IA)

**Mots analysés** : 8125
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
- **Match** : `Phrases 150-154: longueurs [24, 19, 24, 18, 24]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [MED] C01_en_outre
- **Ligne** : 287
- **Match** : `en outre`
- **Contexte** : ...de s'exprimer librement. Ils permettent en outre de relier directement les besoins expri...
- **Suggestion** : Varier : 'De plus', 'Ajoutons que', ou supprimer si le lien est évident
