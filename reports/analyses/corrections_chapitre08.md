# Corrections appliquées au chapitre 08 — méthodes

_Rapport rédigé le 2026-05-14. Périmètre : `08_chapitre8_methodes.md`. Source : `reports/google_scholar_queries.md` (8 phrases prioritaires)._

Principe directeur : ne pas changer le sens scientifique, ne pas inventer de référence, ne pas alourdir le style. Les corrections visent trois objectifs simultanés : convertir les mentions narratives `@cle` (rejetées par les filtres) en citations parenthétiques `[@cle]`, raccourcir les phrases trop longues, retirer les deux-points introducteurs d'énumération et signaler par `<!-- TODO citation : … -->` les sources manquantes plutôt que les inventer.

---

## Vue d'ensemble

| Indicateur | Valeur |
|:-----------|-------:|
| Phrases prioritaires traitées | 8 / 8 |
| Citations Pandoc ajoutées ou corrigées | 8 |
| Nouvelles clés citées | `silic_shadow_2014`, `haag_shadow_2017` |
| TODO citation ouverts | 2 |
| Reformulations sans citation | 3 |
| Lignes modifiées dans le chapitre | 10 (10 insertions, 10 suppressions) |
| Sens scientifique modifié | Aucun |
| Résultats ou figures supprimés | Aucun |

---

## Correction 1 — Pondération par strate (ligne 51)

**Origine.** Phrase 1 de `reports/google_scholar_queries.md` (58 mots, citation absente).

**Avant.**

> « Pour une strate *h*, le poids brut sera défini ainsi : *w*~h~ = (*N*~h~ / *N*) / (*n*~h~ / *n*), où *N*~h~ désigne l'effectif réel de la strate dans la population UMG, *N* l'effectif total de la population cible, *n*~h~ le nombre de répondants de la strate dans l'échantillon et *n* l'effectif total exploitable. »

**Après.**

> « Pour une strate *h*, le poids brut s'exprime comme *w*~h~ = (*N*~h~ / *N*) / (*n*~h~ / *n*). Dans cette formule, *N*~h~ désigne l'effectif réel de la strate dans la population UMG, *N* l'effectif total de la population cible, *n*~h~ le nombre de répondants de la strate dans l'échantillon et *n* l'effectif total exploitable. <!-- TODO citation : manuel de méthodologie d'enquête par sondage (Ardilly, Tillé, ou équivalent) à ajouter à references.bib pour appuyer la formulation classique du poids de post-stratification --> »

**Justification.** La formule de post-stratification est une convention statistique classique pour laquelle aucune source précise n'est disponible dans `references.bib`. Plutôt qu'inventer une citation, un commentaire TODO Markdown invite à ajouter un manuel de référence (Ardilly, Tillé, Cochran). La phrase a été scindée en deux par un point pour soulager une définition trop dense.

**À faire manuellement.** Ajouter une référence type _Les techniques de sondage_ (Ardilly) ou _Sampling Algorithms_ (Tillé) à `references.bib`, puis remplacer le TODO par `[@cle]`.

---

## Correction 2 — Échantillonnage qualitatif intentionnel (ligne 55)

**Origine.** Phrase 5 (43 mots, mention narrative `@miles_qualitative_2014`).

**Avant.**

> « @miles_qualitative_2014 rappellent que l'échantillonnage qualitatif est intentionnel : on choisit les personnes a interroger en fonction de ce qu'elles peuvent apporter a la compréhension du phénomène. »

**Après.**

> « L'échantillonnage qualitatif est intentionnel et conduit à retenir des personnes en fonction de ce qu'elles peuvent apporter à la compréhension du phénomène [@miles_qualitative_2014]. »

**Justification.** Conversion d'une mention narrative type « Miles et al. (2014) rappellent que… » vers le format parenthétique strict imposé par la règle de citation du projet. Le deux-points introducteur est supprimé. La référence existe bien dans `references.bib` sous la clé `miles_qualitative_2014`.

---

## Correction 3 — Diversification maximale de l'échantillonnage qualitatif (ligne 96)

**Origine.** Phrase 4 (45 mots, énumération introduite par « : »).

**Avant.**

> « Les 30 a 40 entretiens semi-directifs seront répartis selon une logique de diversification maximale. L'idée est de couvrir des situations contrastées : des services qui ont avancé dans le numérique et des services qui n'ont pas bougé, des acteurs enthousiastes et des acteurs réticents, des responsables qui ont impulsé des initiatives et d'autres qui les ont freinées. »

**Après.**

> « Les 30 à 40 entretiens semi-directifs seront répartis selon une logique de diversification maximale [@miles_qualitative_2014]. La sélection cherche des situations contrastées sur trois axes. Le premier oppose les services qui ont avancé dans le numérique et ceux qui n'ont pas bougé. Le deuxième distingue les acteurs enthousiastes des acteurs réticents. Le troisième sépare les responsables qui ont impulsé des initiatives de ceux qui les ont freinées. »

**Justification.** Ajout de la citation `[@miles_qualitative_2014]` qui couvre directement la stratégie de _maximum variation sampling_. L'énumération introduite par « : » est dépliée en trois phrases courtes, ce qui supprime la formulation symétrique « X et Y, A et B, … » et améliore la lisibilité.

---

## Correction 4 — Saturation théorique (ligne 120)

**Origine.** Phrase 8 (40 mots, formulation académique typée).

**Avant.**

> « La saturation sera considérée comme atteinte lorsqu'une série d'entretiens successifs n'apporte plus de thème substantiellement nouveau sur les dimensions centrales du modèle, notamment coordination informelle, processus formels, appropriation, compétences, règles d'usage, Shadow IT et Shadow AI. »

**Après.**

> « La saturation sera considérée comme atteinte lorsqu'une série d'entretiens successifs n'apporte plus de thème substantiellement nouveau sur les dimensions centrales du modèle [@miles_qualitative_2014]. Les dimensions concernées sont la coordination informelle, les processus formels, l'appropriation, les compétences, les règles d'usage, le Shadow IT et le Shadow AI. »

**Justification.** Ajout d'une citation parenthétique sur la notion de saturation (`miles_qualitative_2014` propose une définition opérationnelle de la saturation). La virgule introductive « notamment » devient une phrase distincte, ce qui scinde une phrase de 40 mots en deux unités. Glaser et Strauss (1967), source canonique sur la saturation théorique, ne sont pas dans `references.bib` ; un ajout reste possible mais n'est pas indispensable puisque Miles, Huberman et Saldaña traitent la question.

---

## Correction 5 — Mode d'administration mixte du questionnaire (ligne 173)

**Origine.** Phrase 6 (42 mots, formulation diluée).

**Avant.**

> « Ce triple canal n'est pas idéal, car il introduit une source de variabilité. Mais c'est un compromis réaliste dans un contexte ou l'objectif est d'atteindre le maximum de répondants, y compris ceux qui sont les moins connectés, c'est-a-dire précisément ceux dont l'avis compte le plus pour cette recherche. »

**Après.**

> « Ce triple canal n'est pas idéal et introduit une source de variabilité. Il représente toutefois un compromis réaliste pour atteindre le maximum de répondants, notamment les moins connectés, dont l'avis compte particulièrement pour cette recherche. »

**Justification.** La phrase ne nécessitait pas de citation, elle énonçait un compromis méthodologique propre à l'étude. La reformulation supprime la conjonction « Mais », évite la redondance « ceux qui sont les moins connectés, c'est-à-dire précisément ceux dont l'avis compte le plus », et passe de 42 à 30 mots dans la phrase principale.

---

## Correction 6 — Fiche d'information éthique (ligne 187)

**Origine.** Phrase 7 (42 mots, énumération introduite par « : »).

**Avant.**

> « Chaque participant, qu'il s'agisse du questionnaire ou de l'entretien, recevra une fiche d'information qui présente la recherche : son objet, ses objectifs, ce qui est attendu du participant, la manière dont les données seront utilisées, les garanties de confidentialité. »

**Après.**

> « Chaque participant, qu'il s'agisse du questionnaire ou de l'entretien, recevra une fiche d'information préalable. <!-- TODO citation : code éthique de la recherche en sciences humaines (Déclaration d'Helsinki, CCNE ou équivalent national malgache) à ajouter à references.bib --> Ce document présente l'objet et les objectifs de la recherche, ce qui est attendu du participant, la manière dont les données seront utilisées et les garanties de confidentialité. »

**Justification.** L'énumération introduite par « : » est convertie en énumération coordonnée par « et » dans une phrase distincte. Aucun code éthique n'est répertorié dans `references.bib` : un TODO citation est posé pour invitation à ajouter la Déclaration d'Helsinki ou un texte national malgache, plutôt que d'inventer une référence.

**À faire manuellement.** Ajouter une référence éthique pertinente à `references.bib` et remplacer le TODO.

---

## Correction 7 — Formalisation du modèle 4 de Hayes (ligne 249)

**Origine.** Mention narrative `@hayes_mediation_2013` repérée hors des phrases de top 8 mais bloquante pour le rendu Pandoc.

**Avant.**

> « Le modèle 4 de médiation simple, tel que formalisé par @hayes_mediation_2013, sera estimé sans recours à SPSS. »

**Après.**

> « Le modèle 4 de médiation simple, dans sa formalisation classique [@hayes_mediation_2013], sera estimé sans recours à SPSS. »

**Justification.** Conversion vers le format parenthétique strict. La phrase reste fidèle, l'attribution est conservée.

---

## Correction 8 — Modèles 7 et 14 de Hayes en médiation modérée (ligne 253)

**Origine.** Phrase 2 (48 mots, mention narrative).

**Avant.**

> « Des analyses complémentaires pourront etre conduites avec les modèles 7 ou 14 de @hayes_mediation_2013 (médiation modérée), directement disponibles dans le module jAMM de Jamovi v.2.6, si des effets de modération sont suspectés (par exemple, le role modérateur de l'établissement ou de la catégorie d'acteur). »

**Après.**

> « Des analyses complémentaires pourront être conduites avec les modèles 7 ou 14 de médiation modérée [@hayes_mediation_2013], directement disponibles dans le module jAMM de Jamovi v.2.6, si des effets de modération sont suspectés. Le rôle modérateur de l'établissement ou de la catégorie d'acteur pourra alors être testé. »

**Justification.** Conversion vers `[@hayes_mediation_2013]` parenthétique. La parenthèse « (par exemple, le rôle modérateur… ) » est extraite vers une phrase indépendante, ce qui ramène la phrase principale de 48 à 33 mots et supprime les parenthèses imbriquées.

---

## Correction 9 — Code transversal Shadow IT / Shadow AI (ligne 267)

**Origine.** Phrase 3 (48 mots, formulation académique typée sans citation).

**Avant.**

> « Le Shadow IT sera traité comme un code transversal dans cette grille semi-ouverte. Seront codés sous cette entrée les usages professionnels d'outils non validés ou non gouvernés par le Service TIC, les contournements de procédures, les solutions de service construites hors SI officiel, ainsi que les usages de Shadow AI lorsque l'intelligence artificielle générative est mobilisée sans cadre institutionnel. »

**Après.**

> « Le Shadow IT sera traité comme un code transversal dans cette grille semi-ouverte [@silic_shadow_2014; @haag_shadow_2017]. Trois types d'usages relèvent de cette entrée. Le premier rassemble les usages professionnels d'outils non validés ou non gouvernés par le service TIC institutionnel. Le deuxième regroupe les contournements de procédures et les solutions construites hors système d'information officiel. Le troisième inclut les usages de Shadow AI, lorsque l'intelligence artificielle générative est mobilisée sans cadre institutionnel. »

**Justification.** Ajout de deux citations canoniques sur le Shadow IT, `silic_shadow_2014` (« Shadow IT: A View from Behind the Curtain », _Computers & Security_) et `haag_shadow_2017` (« Shadow IT », _Business & Information Systems Engineering_). Toutes deux figurent dans `references.bib` avec une couverture conceptuelle directe. L'énumération coordonnée par « ainsi que » est restructurée en trois phrases courtes annoncées par « Trois types d'usages », ce qui évite la liste linéaire et clarifie la structure.

---

## Correction 10 — Outils complémentaires de Miles, Huberman et Saldaña (ligne 271)

**Origine.** Mention narrative `@miles_qualitative_2014` en début de phrase, hors phrases prioritaires mais bloquante pour le rendu Pandoc.

**Avant.**

> « @miles_qualitative_2014 proposent des outils complémentaires qui seront utilisés : les matrices thématiques (pour croiser les thèmes avec les cas), les réseaux causaux (pour représenter les relations entre facteurs), et les tableaux de synthèse (pour comparer les cas entre eux). »

**Après.**

> « Trois outils complémentaires structurent cette analyse [@miles_qualitative_2014]. Les matrices thématiques croisent les thèmes avec les cas. Les réseaux causaux représentent les relations entre facteurs. Les tableaux de synthèse permettent la comparaison entre cas. »

**Justification.** Conversion vers la forme parenthétique. L'énumération introduite par « : » et les trois parenthèses descriptives sont éclatées en quatre phrases courtes, ce qui supprime la structure « X (pour Y), A (pour B), C (pour D) » et clarifie la fonction de chaque outil.

---

## Passages laissés en TODO

Deux passages reçoivent un commentaire `<!-- TODO citation : … -->` plutôt qu'une citation provisoire. Le commentaire HTML est invisible dans le rendu Pandoc mais facilement retrouvable par `grep -n "TODO citation" 08_chapitre8_methodes.md`.

| Ligne | Sujet | Source à ajouter manuellement |
|:-----:|:------|:------------------------------|
| 51 | Pondération de post-stratification | Manuel d'enquête (Ardilly, Tillé ou Cochran) |
| 187 | Information du participant et consentement | Code éthique (Helsinki, CCNE ou texte national malgache) |

---

## Points à vérifier manuellement dans Google Scholar

Pour les passages qui restent longs ou très descriptifs, une vérification Scholar manuelle est utile. Procédure : recopier la phrase entre guillemets, examiner les résultats, ajouter une citation si une source pertinente apparaît, ou reformuler.

1. **Définition opérationnelle de la saturation théorique** (l. 120) — chercher « saturation » + Miles, Glaser, Strauss pour confirmer que la formulation reste suffisamment distincte des sources canoniques.
2. **Logique de diversification maximale** (l. 96) — chercher « maximum variation sampling » dans des manuels francophones (Paillé, Mucchielli).
3. **Définition du Shadow IT comme code transversal** (l. 267) — vérifier que la formulation des trois types d'usages ne se rapproche pas trop d'une typologie publiée (Silic, Haag, Kopper).
4. **Compromis triple canal d'administration** (l. 173) — vérifier que la justification ne paraphrase pas un manuel de méthodologie d'enquête.

---

## Ce qui n'a pas été modifié

- Aucun résultat statistique ou figure n'a été touché.
- Aucun chapitre autre que `08_chapitre8_methodes.md` n'a été modifié.
- Aucune référence n'a été ajoutée à `references.bib` (les TODO renvoient à des ajouts manuels ultérieurs).
- Le contenu scientifique du chapitre 8 reste identique : effectifs cibles, plan d'échantillonnage, instruments, procédure de pondération, modèles statistiques mobilisés, traitement qualitatif.
- Les sections non signalées par le rapport d'audit (8.4 et 8.5 notamment) n'ont pas été retouchées.

---

## Comparaison avant / après

Les audits `extract_similarity_queries.py` et `generate_integrity_summary.py` ont été relancés après corrections. Effets mesurés.

### Sur le chapitre 08 isolément

| Indicateur (chap 08) | Avant | Après | Delta |
|:---------------------|------:|------:|------:|
| Phrases longues extraites (≥ 25 mots) | 106 | 102 | −4 |
| Phrases sans citation dans le paragraphe | 100 | 88 | **−12** |
| Phrases sans citation dans la phrase | 105 | 99 | −6 |
| Rang dans le classement « chapitres à risque » | 2 / 16 | 3 / 16 | −1 |

### Sur l'ensemble du manuscrit

| Indicateur global | Avant | Après | Delta |
|:------------------|------:|------:|------:|
| Phrases longues extraites | 926 | 922 | −4 |
| Phrases sans citation dans le paragraphe | 511 | 499 | −12 |
| Phrases sans citation dans la phrase | 705 | 699 | −6 |

### Lecture

La baisse de douze unités sur l'indicateur le plus sensible (phrases sans citation dans le paragraphe) correspond aux huit corrections à valeur citée (deux mentions narratives Miles, deux mentions narratives Hayes, deux citations Shadow IT ajoutées, deux citations Miles ajoutées) plus quelques effets secondaires de scission de paragraphes longs. Aucune phrase nouvelle n'a été introduite par les reformulations.

Le chapitre 08 passe du rang 2 au rang 3 des chapitres à risque. Il reste prioritaire car 88 phrases longues n'ont toujours pas de citation, mais cela reflète désormais la spécificité du chapitre méthodes : beaucoup de phrases descriptives de protocole qui n'appellent pas de référence externe.
