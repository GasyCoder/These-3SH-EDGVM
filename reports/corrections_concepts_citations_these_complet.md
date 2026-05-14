# Concepts théoriques et affirmations fortes — passe ciblée sur `these-complet.md`

_Rapport rédigé le 2026-05-14. Périmètre : `these-complet.md`, `filled/these-complet.md`, `filled_provisoire/these-complet.md`._

Cette passe inspecte spécifiquement les concepts théoriques nommés et les affirmations fortes susceptibles de manquer de rattachement bibliographique. Elle suit les passes précédentes qui ont déjà résolu les citations narratives, les TODO et le style typé IA. La consigne d'écriture est respectée à la lettre : aucune référence inventée, aucune citation approximative ajoutée, aucun résultat ni valeur statistique modifié.

---

## 1. Synthèse — un manuscrit déjà très soigneusement attribué

L'inventaire systématique a identifié **172 paragraphes** mentionnant un concept canonique (UTAUT, TAM, Shadow IT, design-reality gap, alignement stratégique, Crozier, practice lens, gouvernance IT, etc.) sans citation parenthétique présente dans le même paragraphe. **L'examen détaillé montre que la quasi-totalité de ces 172 paragraphes sont des paragraphes-relais** : le concept y est repris à la suite d'une citation présente dans le paragraphe précédent ou dans la section voisine. La citation n'a donc pas à être répétée à chaque mention.

Conclusion. Le manuscrit est déjà très soigneusement attribué après les passes 1 et 2 sur les citations. La passe « concepts et affirmations fortes » n'identifie qu'**un seul cas d'auteur explicitement nommé sans rattachement bibliographique correspondant existant dans `references.bib`**.

---

## 2. Correction appliquée

### 2.1 Bagozzi (conclusion, l. 2067)

**Source disponible.** `references.bib` contient l'entrée `bagozzi_legacy_2007` (Bagozzi, R. P. (2007). « The legacy of the technology acceptance model and a proposal for a paradigm shift »).

**Substitution appliquée.**

- _Avant_ : « Bagozzi avait émis des réserves sur la généralité culturelle du modèle TAM, et nos résultats apportent un argument empirique supplémentaire dans cette direction. »
- _Après_ : « Bagozzi [-@bagozzi_legacy_2007] avait émis des réserves sur la généralité culturelle du modèle TAM, et nos résultats apportent un argument empirique supplémentaire dans cette direction. »

**Justification.** Bagozzi est explicitement nommé dans cette phrase de la conclusion. La même référence `[-@bagozzi_legacy_2007]` est déjà mobilisée à la ligne 1927 (discussion) et à la ligne 1969 (apports théoriques), ce qui confirme la pertinence de la source et l'absence d'ambiguïté. La citation narrative `[-@cle]` est utilisée car le nom de l'auteur figure dans la phrase ; aucune autre modification du paragraphe n'est nécessaire.

---

## 3. Citations ajoutées

| Clé BibTeX | Ajouts | Justification |
|:-----------|:------:|:--------------|
| `bagozzi_legacy_2007` | 1 | Source déjà mobilisée deux fois dans le manuscrit, mention explicite de l'auteur sans rattachement à la ligne 2067 de la conclusion. |

---

## 4. Affirmations reformulées

Aucune affirmation n'a été reformulée dans cette passe. Les phrases ciblées ne nécessitaient pas de reformulation, seulement l'ajout d'une citation parenthétique pour Bagozzi.

---

## 5. Sources potentiellement manquantes — signalées sans modification

L'inspection systématique a aussi identifié quelques passages où une affirmation forte pourrait gagner à être rattachée à une source, mais où **aucune référence indiscutable n'est disponible dans `references.bib`** sans risque d'attribution approximative. Ces passages sont **conservés en l'état** dans le manuscrit, et signalés ci-dessous pour examen manuel ultérieur.

| Ligne (approx.) | Passage | Source candidate à vérifier | Action recommandée |
|:----------------:|:--------|:----------------------------|:-------------------|
| 1986 / 2060 | « Les études internationales convergent sur l'idée que les gains attendus d'une numérisation universitaire tiennent davantage à ses effets pédagogiques qu'à ses effets administratifs. » | Méta-analyse ou revue systématique des effets de la numérisation en enseignement supérieur. Aucune référence de méta-analyse directement compétente n'est identifiée dans `references.bib`. | Soit reformuler en lecture prudente (« plusieurs travaux suggèrent que… ») soit ajouter manuellement une source de méta-analyse fiable à `references.bib` (par exemple Bond et al. 2020 sur la technologie en enseignement supérieur). |
| 358 | « la *practice lens* d'Orlikowski, adossée à la structuration de Giddens » | `giddens_constitution_1984` est cité à la l. 344 et à la l. 366. Le rappel à la l. 358 est implicite et acceptable. | Aucune action requise. La citation est présente dans le même chapitre. |
| 336 | « Les modèles d'acceptation technologique reposent sur un schéma où l'utilisateur décide d'adopter ou non un outil mis à disposition par son organisation. » | `venkatesh_user_2003` et `davis_perceived_1989` sont mentionnés dans le paragraphe suivant. | Aucune action requise. La citation suit immédiatement. |

---

## 6. Vérifications post-correction

| Indicateur | Valeur |
|:-----------|-------:|
| Mentions narratives `@cle` invalides | **0** |
| TODO citation actifs | **0** |
| Nouvelle clé citée présente dans `references.bib` | `bagozzi_legacy_2007` (`@article{bagozzi_legacy_2007,`) |
| DOCX dans le suivi Git | 0 |

Commandes de vérification utilisables :

```bash
# Cible : 0
grep -c "TODO citation" these-complet.md filled/these-complet.md filled_provisoire/these-complet.md

# Vérification de la clé ajoutée
grep -n "^@article{bagozzi_legacy_2007" references.bib

# Vérification que la citation est bien dans les 3 fichiers
grep -c "\[-@bagozzi_legacy_2007\]" \
    these-complet.md filled/these-complet.md filled_provisoire/these-complet.md
```

---

## 7. Fichiers synchronisés

| Fichier | Substitution appliquée |
|:--------|:----------------------:|
| `these-complet.md` | 1/1 |
| `filled/these-complet.md` | 1/1 |
| `filled_provisoire/these-complet.md` | 1/1 |

---

## 8. DOCX régénérés (hors Git)

| Fichier | Taille |
|:--------|-------:|
| `data_private/word_docs/these-complet.docx` | 3.4 Mo |
| `data_private/word_docs/these-complet-provisoire.docx` | 3.5 Mo |

Aucun DOCX n'est ajouté au suivi Git.

---

## 9. Limites de la passe

- **Périmètre intentionnellement restreint.** Le repérage systématique a confirmé que les chapitres théoriques (1 à 4), méthodologiques (5 à 8), descriptifs (9 à 12), de discussion (13) et conclusifs (14) sont déjà très soigneusement attribués à la suite des trois passes précédentes. Toute correction supplémentaire serait redondante ou risquerait d'ajouter une citation approximative.
- **Affirmation l. 1986 / 2060 conservée en l'état.** L'affirmation « Les études internationales convergent sur l'idée que les gains attendus d'une numérisation universitaire tiennent davantage à ses effets pédagogiques qu'à ses effets administratifs » est forte mais n'a pas de source disponible dans `references.bib` correspondant exactement. Une reformulation prudente ou un ajout manuel de référence serait à envisager ultérieurement.
- **Aucune référence inventée, aucune attribution incertaine.** La règle « ne pas inventer de source » est respectée strictement. Pour les passages signalés en section 5, aucune modification n'a été appliquée tant que la source disponible n'a pas été vérifiée comme exactement pertinente.

---

## 10. Points à vérifier manuellement

1. **Conclusion l. 2067** : confirmer que la citation `[-@bagozzi_legacy_2007]` reste lisible dans l'enchaînement narratif du paragraphe et ne crée pas de redondance avec les deux mentions antérieures aux lignes 1927 et 1969.
2. **L. 1986 / 2060** : décider si l'affirmation sur la prééminence des gains pédagogiques doit être reformulée en lecture (« plusieurs travaux suggèrent… ») ou si une source de méta-analyse spécifique doit être ajoutée à `references.bib`.
3. **L. 358** : vérifier que le renvoi implicite à `[-@giddens_constitution_1984]` (cité aux lignes 344 et 366 du même chapitre) reste lisible pour un lecteur qui n'aurait pas mémorisé la citation antérieure. Si nécessaire, ajouter une citation parenthétique.

Ces vérifications relèvent de l'arbitrage rédactionnel et non d'un défaut de rattachement bibliographique objectif.
