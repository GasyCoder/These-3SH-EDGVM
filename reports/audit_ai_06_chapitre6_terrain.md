# Audit anti-IA : 06_chapitre6_terrain.md

**Score IA** : 25/100 
(Risque modéré)

**Mots analysés** : 880
**Problèmes détectés** : 5

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| connecteurs | 2 |
| structure_stat | 1 |
| vocabulaire | 1 |
| conclusions | 1 |

## Résumé par sévérité

- **high** !!! : 2
- **medium** !! : 2
- **low** ! : 1

## Détails

### 1. [MED] STAT_monotone_sequence
- **Match** : `Phrases 14-18: longueurs [12, 9, 12, 11, 10]`
- **Contexte** : Séquence de 5 phrases de longueur quasi identique
- **Suggestion** : Varier la longueur dans ce passage. Couper ou fusionner certaines phrases.

### 2. [MED] VOCAB_notamment
- **Match** : `'notamment' : 2x (4.0‰)`
- **Contexte** : Sur 498 mots analysés
- **Suggestion** : Le mot 'notamment' apparaît 2 fois (4.0 pour mille). Un humain varie davantage ses connecteurs.

### 3. [HIGH] C01_il_convient
- **Ligne** : 9
- **Match** : `il convient de`
- **Contexte** : ...es matériels et les méthodes mobilisés, il convient de présenter le terrain sur lequel la rech...
- **Suggestion** : Tic IA typique. Reformuler en phrase active directe

### 4. [HIGH] C01_il_convient
- **Ligne** : 95
- **Match** : `Il convient de`
- **Contexte** : ...ificités locales de chaque université.  Il convient de noter que le paysage universitaire publ...
- **Suggestion** : Tic IA typique. Reformuler en phrase active directe

### 5. [LOW] C06_chapitre_suivant
- **Ligne** : 99
- **Match** : `Le chapitre suivant présente`
- **Contexte** : ...nnées si les conditions le permettent.  Le chapitre suivant présente les matériels mobilisés pour la collect...
- **Suggestion** : Transition mécanique. Acceptable en thèse mais vérifier la formulation
