# TODO citations — état global

_Rapport rédigé le 2026-05-14. Périmètre : `these-complet.md`, `filled/these-complet.md`, `filled_provisoire/these-complet.md`._

Cette liste rassemble les passages où une citation est attendue mais où aucune référence fiable n'existe encore dans `references.bib`. Plutôt qu'inventer une source, un commentaire HTML `<!-- TODO citation : … -->` invisible dans le rendu Pandoc est inséré dans le manuscrit. Il est facilement retrouvable par `grep -n "TODO citation"`.

**Principe.** Aucune référence n'est ajoutée à `references.bib` sans vérification manuelle de la source. La résolution d'un TODO implique trois étapes : trouver une source fiable, l'ajouter à `references.bib`, remplacer le commentaire par `[@cle]` dans les trois fichiers `these-complet.md`.

---

## Synthèse

| Indicateur | Valeur |
|:-----------|-------:|
| TODO citation actifs (chacun présent dans les 3 fichiers) | 2 |
| Priorité haute (sujet méthodologique central) | 1 |
| Priorité moyenne (renvoi de bonne pratique éthique) | 1 |
| Sources candidates déjà identifiées | 2 ouvrages méthodologiques + 1 corpus éthique |

---

## Détail des TODO

### TODO 1 — Pondération de post-stratification

**Ligne 956 dans `these-complet.md` (chapitre 8, section 8.2.1).**

**Contexte du passage.**

> « Pour une strate *h*, le poids brut s'exprime comme *w*~h~ = (*N*~h~ / *N*) / (*n*~h~ / *n*). Dans cette formule, *N*~h~ désigne l'effectif réel de la strate dans la population UMG, *N* l'effectif total de la population cible, *n*~h~ le nombre de répondants de la strate dans l'échantillon et *n* l'effectif total exploitable. <!-- TODO citation : manuel de méthodologie d'enquête par sondage (Ardilly, Tillé, ou équivalent) à ajouter à references.bib pour appuyer la formulation classique du poids de post-stratification --> »

**Sujet.** Formulation classique du poids de post-stratification dans une enquête par sondage stratifiée non proportionnelle.

**Sources recommandées.**

- Ardilly, P. (2006). _Les techniques de sondage_. Technip. (manuel français de référence en théorie des sondages).
- Tillé, Y. (2001). _Théorie des sondages : échantillonnage et estimation en populations finies_. Dunod.
- Cochran, W. G. (1977). _Sampling Techniques_ (3e édition). Wiley.

**Action recommandée.** Ajouter l'une de ces trois entrées à `references.bib` (Ardilly est le plus accessible pour un lectorat francophone), puis remplacer le commentaire par la citation parenthétique correspondante.

**Priorité.** Haute — la formule est un élément méthodologique central qui justifie la procédure de redressement de l'échantillon.

---

### TODO 2 — Information du participant et consentement éclairé

**Ligne 1092 dans `these-complet.md` (chapitre 8, section 8.5).**

**Contexte du passage.**

> « Chaque participant, qu'il s'agisse du questionnaire ou de l'entretien, recevra une fiche d'information préalable. <!-- TODO citation : code éthique de la recherche en sciences humaines (Déclaration d'Helsinki, CCNE ou équivalent national malgache) à ajouter à references.bib --> Ce document présente l'objet et les objectifs de la recherche, ce qui est attendu du participant, la manière dont les données seront utilisées et les garanties de confidentialité. Le consentement sera recueilli par écrit avant toute collecte de données. »

**Sujet.** Renvoi à un cadre éthique reconnu pour l'information du participant et le recueil du consentement éclairé.

**Sources recommandées.**

- Association médicale mondiale (2013). _Déclaration d'Helsinki — Principes éthiques applicables à la recherche médicale impliquant des êtres humains_. (Référence internationale historique applicable à la recherche en sciences humaines.)
- Comité consultatif national d'éthique (CCNE) — Avis pertinents sur la recherche en sciences humaines et sociales.
- Texte national malgache, si disponible, sur l'éthique de la recherche universitaire.
- À défaut, Beauchamp, T. L. & Childress, J. F. (2019). _Principles of Biomedical Ethics_. Oxford University Press.

**Action recommandée.** Choisir une source institutionnelle reconnue par l'EDGVM ou l'université de Mahajanga si possible, l'ajouter à `references.bib`, puis remplacer le commentaire par la citation parenthétique. Si aucune source nationale n'est disponible, la Déclaration d'Helsinki reste la référence par défaut acceptée internationalement.

**Priorité.** Moyenne — l'engagement éthique est explicite dans le passage. La citation renforcerait la traçabilité du cadre normatif sans modifier le fond.

---

## Procédure pour résoudre un TODO

1. Identifier une source fiable disponible dans une bibliothèque universitaire ou en accès libre.
2. Ajouter une entrée BibTeX à `references.bib` avec une clé conforme à la nomenclature `auteur_motcle_annee`.
3. Vérifier la résolution par Pandoc avec une compilation test : `pandoc these-complet.md --citeproc --bibliography=references.bib --csl=apa.csl -o /tmp/test.docx`.
4. Remplacer le commentaire `<!-- TODO citation : … -->` par `[@cle]` dans les trois fichiers de synchronisation :
   - `these-complet.md`
   - `filled/these-complet.md`
   - `filled_provisoire/these-complet.md`
5. Recompiler les DOCX avec `bash scripts/build_docx.sh these` puis `bash scripts/build_docx.sh provisoire`.
6. Mettre à jour le présent rapport en supprimant l'entrée résolue.

---

## Comment vérifier les TODO restants

```bash
grep -n "TODO citation" these-complet.md
grep -n "TODO citation" filled/these-complet.md
grep -n "TODO citation" filled_provisoire/these-complet.md
```

Les trois fichiers doivent renvoyer le même nombre de TODO. Un écart signale une désynchronisation à corriger immédiatement.
