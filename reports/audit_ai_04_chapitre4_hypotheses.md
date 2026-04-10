# Audit anti-IA : 04_chapitre4_hypotheses.md
**Mode** : rewrite

**Score IA** : 1/100 
(Faible risque de détection IA)

**Mots analysés** : 1451
**Problèmes détectés** : 1

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| adverbes | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 0
- **low** ! : 1

## Détails des détections

### 1. [LOW] C03_significativement
- **Ligne** : 33
- **Match** : `significativement`
- **Contexte** : ...tage de fichiers, planification) seront significativement plus élevés que les scores d'usage pour...
- **Suggestion** : En statistiques OK. Sinon, tic IA. Préciser le degré
