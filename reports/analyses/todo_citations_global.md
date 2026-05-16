# TODO citations — état global

_Rapport mis à jour le 2026-05-14. Périmètre : `these-complet.md`, `filled/these-complet.md`, `filled_provisoire/these-complet.md`._

Cette liste rassemble les passages où une citation est attendue mais où aucune référence fiable n'existe encore dans `references.bib`. Plutôt qu'inventer une source, un commentaire HTML `<!-- TODO citation : … -->` invisible dans le rendu Pandoc est inséré dans le manuscrit.

**Statut actuel.** Tous les TODO citation précédemment ouverts ont été résolus. Aucun commentaire `<!-- TODO citation -->` ne subsiste dans les trois fichiers globaux ni dans le chapitre 8 individuel.

---

## Synthèse

| Indicateur | Valeur |
|:-----------|-------:|
| TODO citation actifs (`these-complet.md`) | **0** |
| TODO citation actifs (`filled/these-complet.md`) | **0** |
| TODO citation actifs (`filled_provisoire/these-complet.md`) | **0** |
| TODO citation actifs (`08_chapitre8_methodes.md`) | **0** |
| Références ajoutées à `references.bib` lors de cette passe | 2 |

---

## TODO résolus dans cette passe

### TODO 1 — Pondération de post-stratification — RÉSOLU

**Ligne 956 dans `these-complet.md` (chapitre 8, section 8.2.1).**

**Référence ajoutée à `references.bib` :**

```bibtex
@book{ardilly_techniques_2006,
    author = {Ardilly, Pascal},
    title = {Les techniques de sondage},
    edition = {2},
    year = {2006},
    publisher = {Technip},
    address = {Paris},
    language = {fr},
    isbn = {9782710808770},
    keywords = {sondage, échantillonnage stratifié, post-stratification, redressement, méthodologie d'enquête},
}
```

**Substitution appliquée.**

- Avant : « `…(*n*~h~ / *n*). <!-- TODO citation : manuel de méthodologie d'enquête par sondage… -->` »
- Après : « `…(*n*~h~ / *n*) [@ardilly_techniques_2006]. Dans cette formule…` »

La citation parenthétique est placée immédiatement après la formule, à l'endroit où l'attribution méthodologique a le plus de sens. Le reste du paragraphe est inchangé.

### TODO 2 — Information du participant et consentement éclairé — RÉSOLU

**Ligne 1092 dans `these-complet.md` (chapitre 8, section 8.5).**

**Référence ajoutée à `references.bib` :**

```bibtex
@misc{wma_helsinki_2013,
    author = {{World Medical Association}},
    title = {Déclaration d'Helsinki de l'AMM — Principes éthiques applicables à la recherche médicale impliquant des êtres humains},
    year = {2013},
    month = oct,
    howpublished = {Adoptée par la 64e Assemblée générale de l'AMM, Fortaleza, Brésil},
    url = {https://www.wma.net/policies-post/wma-declaration-of-helsinki-ethical-principles-for-medical-research-involving-human-subjects/},
    language = {fr},
    keywords = {éthique de la recherche, consentement éclairé, protection des participants, droits humains},
}
```

**Substitution appliquée.**

- Avant : « `…recevra une fiche d'information préalable. <!-- TODO citation : code éthique de la recherche en sciences humaines… --> Ce document…` »
- Après : « `…recevra une fiche d'information préalable, conforme aux principes éthiques internationaux applicables à la recherche impliquant des personnes humaines [@wma_helsinki_2013]. Ce document…` »

La citation est rattachée à la mention explicite des principes éthiques, ce qui rend le rattachement bibliographique lisible pour le lecteur. La Déclaration d'Helsinki est la référence internationale historique applicable, sa transposition aux sciences humaines et sociales est documentée et largement admise.

---

## Vérification

```bash
# Aucun TODO citation
grep -c "TODO citation" these-complet.md filled/these-complet.md filled_provisoire/these-complet.md
# Devrait afficher 0 pour chaque fichier.

# Les deux clés sont bien dans references.bib
grep -E "^@.*\{(ardilly_techniques_2006|wma_helsinki_2013)" references.bib

# Les deux citations sont bien dans les 3 fichiers globaux
grep -c "\[@ardilly_techniques_2006\]\|\[@wma_helsinki_2013\]" \
  these-complet.md filled/these-complet.md filled_provisoire/these-complet.md
# Devrait afficher 2 pour chaque fichier.
```

---

## Note sur le choix des sources

**Pondération de post-stratification.** Ardilly (2006) est le manuel francophone de référence en théorie des sondages, largement utilisé dans les écoles doctorales françaises. Cochran (1977) reste la source anglophone canonique, mais Ardilly présente l'avantage de la langue de rédaction de la thèse et d'une accessibilité plus directe pour un lectorat francophone. Tillé (2001) constitue une alternative valable pour une orientation plus formelle.

**Éthique de la recherche.** La Déclaration d'Helsinki dans sa version 2013 (Fortaleza) est la référence internationale appliquée à toute recherche impliquant des personnes humaines, y compris en sciences humaines et sociales. Pour Madagascar, aucun cadre éthique national spécifique à la recherche en sciences humaines n'est connu à ce jour. Si un tel cadre devenait disponible (par exemple via le MESupReS ou un comité institutionnel UMG), il pourrait être ajouté en complément ou substitution.

---

## Procédure pour de futurs TODO

1. Identifier une source fiable dans une bibliothèque universitaire ou en accès libre.
2. Ajouter une entrée BibTeX à `references.bib` avec une clé `auteur_motcle_annee`.
3. Tester la compilation avec `bash scripts/build_docx.sh these`.
4. Remplacer le commentaire `<!-- TODO citation -->` par `[@cle]` dans les trois fichiers de synchronisation.
5. Recompiler les DOCX.
6. Mettre à jour ce rapport.
