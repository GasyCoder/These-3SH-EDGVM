# Audit anti-IA : 15_annexe_glossaire.md
**Mode** : detect

**Score IA** : 12/100 
(Faible risque de détection IA)

**Mots analysés** : 840
**Problèmes détectés** : 3

## Résumé par catégorie

| Catégorie | Occurrences |
|:----------|:----------:|
| connecteurs | 2 |
| vocabulaire | 1 |

## Résumé par sévérité

- **high** !!! : 0
- **medium** !! : 2
- **low** ! : 1

## Détails des détections

### 1. [MED] VOCAB_notamment
- **Match** : `'notamment' : 2x (3.7‰)`
- **Contexte** : Sur 545 mots analysés
- **Suggestion** : Le mot 'notamment' apparaît 2 fois (3.7 pour mille). Un humain varie davantage ses connecteurs.

### 2. [LOW] C01_en_effet
- **Ligne** : 21
- **Match** : `en effet`
- **Contexte** : ...ndépendante sur une variable dépendante en effet direct et effet indirect, ce dernier tr...
- **Suggestion** : Acceptable ponctuellement mais surutilisé par les IA. Vérifier la fréquence

### 3. [MED] C01_par_ailleurs
- **Ligne** : 33
- **Match** : `par ailleurs`
- **Contexte** : ...nkatesh_user_2003]. Le modèle distingue par ailleurs quatre variables modératrices (genre, â...
- **Suggestion** : Varier : 'D'un autre côté', 'Sur un autre plan', ou supprimer
