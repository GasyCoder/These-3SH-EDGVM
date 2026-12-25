# Audit anti-IA : manuscript/13_partie4_discussion.md
**Mode** : detect

**Score IA** : 1/100 
(Faible risque de détection IA)

**Mots analysés** : 10428
**Problèmes détectés** : 2

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| structure_stat | 1 |
| connecteurs | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 1
- **low** ! : 1

## Détails des détections

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 9-13: longueurs [14, 19, 16, 16, 16]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [LOW] C01_en_effet
- **Ligne** : 131
- **Match** : `en effet`
- **Contexte** : ...qués à l'enseignement supérieur gagnent en effet à être testés sur des services concrets...
- **Suggestion** : Acceptable ponctuellement mais surutilisé par les IA. Vérifier la fréquence
