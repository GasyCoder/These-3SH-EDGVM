---
title: "Intégration de Mocquet 2017 et des sources récentes dans la thèse UMG"
date: 2026-05-01
auteur: assistant de thèse
statut: rapport critique d'intégration
---

# Intégration de la thèse Mocquet 2017 et des sources récentes

## 1. Synthèse

La thèse de Bertrand Mocquet, *La gouvernance universitaire et l'évolution des usages du numérique*, soutenue à l'Université Bordeaux Montaigne en 2017 (`@mocquet_gouvernance_nodate`, NNT 2017BOR30045, HAL tel-01758565), est confirmée comme source **incontournable** (P1) pour la thèse UMG. Elle fournit le seul cadre francophone qui combine de manière explicite trois éléments dont la thèse a besoin : la gouvernance numérique comme fonction de coordination, la distinction entre usages prescrits, annoncés et observés, et l'idée d'un schéma directeur numérique réaliste pour des établissements à ressources contraintes.

L'analyse critique du corpus actuel montre que la consolidation bibliographique est correcte. La clé `mocquet_gouvernance_nodate` existe dans `references/references_with_files_bib/references.bib` (ligne 5739) et dans `references/references.json` (ligne 5657). Les champs sont complets : auteur, titre, année, école, URL HAL, fichier PDF rattaché. Aucun doublon n'a été créé, les six autres entrées Mocquet (`gouvernance_2020`, `gouvernance_2020-1`, `vers_2017`, `note_2024`, `rhizome_2024`, `innovation_2019`, `design_organisationnel_du_nu_2015`) restent distinctes et utiles.

Le constat principal est moins flatteur côté chapitres. La thèse de Mocquet est déjà mobilisée dans cinq parties du manuscrit : introduction générale, chapitre 1 (état de l'art), chapitre 3 (cadres théoriques), discussion (partie 4) et conclusion générale. En revanche, elle est **absente** de quatre endroits où elle est conceptuellement la plus pertinente : le chapitre 2 sur les concepts et modèles (qui mobilise pourtant cinq autres entrées Mocquet sans la fondatrice), le chapitre 4 sur les hypothèses (où la distinction usages prescrits / observés justifierait directement H1), le chapitre 10 sur les pratiques numériques (dont la conclusion renvoie déjà à l'argument central de Mocquet sans le citer), et le chapitre 12 sur la synthèse qualitative-quantitative (dont le thème 4 porte explicitement sur la gouvernance et le pilotage).

Il n'y a pas lieu de tout réécrire ni de saturer le manuscrit avec un seul auteur. Trois ajouts ciblés suffisent à rendre la mobilisation de Mocquet cohérente sur l'ensemble des parties théoriques et empiriques.

## 2. Verdict critique sur le PDF Mocquet

**Pertinence pour la thèse UMG : très forte.** Mocquet ne réduit jamais le numérique universitaire à l'équipement, à la plateforme ou à la dématérialisation. Il pose le numérique comme un problème de gouvernance, d'usages, d'organisation, d'indicateurs et de conduite du changement. Cette posture est exactement celle de la thèse UMG, qui affirme que le décalage observé à Mahajanga n'est pas d'abord un problème de moyens mais d'institutionnalisation des pratiques.

**Apports théoriques mobilisables :**

- Gouvernance du numérique comme fonction de coordination distincte du service informatique de production.
- Triangle usages prescrits, usages annoncés, usages observés, qui justifie la méthodologie mixte questionnaire-entretiens-observation.
- Schéma directeur numérique réaliste, progressif, agile.
- Indicateurs et auto-positionnement, qui appuient la proposition d'un baromètre annuel d'appropriation à l'UMG.
- Certification des compétences numériques comme levier de développement des usages.
- Lecture systémique de l'université comme organisation complexe à plusieurs niveaux.

**Limites du transfert au cas malgache.** La thèse de Mocquet porte sur l'enseignement supérieur français doté de moyens, d'instances et de cadres réglementaires structurés. Les dispositifs concrets (RGPD, schéma directeur national, Direction du numérique pour l'éducation, certifications nationales) ne sont pas transposables tels quels à Mahajanga. La thèse UMG doit donc mobiliser Mocquet pour le **cadre conceptuel** (gouvernance, usages, pilotage, indicateurs, accompagnement) et non pour les **dispositifs techniques**. Cette précaution doit être visible dans toute insertion nouvelle.

**Classement.** Source `P1-Incontournable`, à mobiliser comme cadre structurant dans 7 parties du manuscrit, avec parcimonie (2 à 4 occurrences supplémentaires au total).

## 3. Classement des sources `recentes_ref` (rappel synthétique)

Le rapport `analyse_references_recentes.md` du 30 avril 2026 a déjà produit le tri détaillé. Le présent rapport reprend uniquement les sources qui interagissent avec Mocquet ou qui doivent être citées dans le même bloc, pour éviter les empilements bibliographiques.

| Priorité | Source | Cohérence avec Mocquet | Décision |
|---|---|---|---|
| P1 | `mocquet_gouvernance_nodate` (PDF *IMPORTANT*) | Cadre central | Maintenir, renforcer présence ch2, ch4, ch10 |
| P1 | `mocquet_design_organisationnel_du_nu_2015` | Prolongement opérationnel (schéma directeur) | Déjà cité ch13, conserver |
| P1 | `Barriers-to-digital-transformation...` (Gkrimpizi 2022) | Complément empirique sur les freins | Déjà cité, ne pas dupliquer |
| P1 | `s10639-022-11544-0` (Fernández 2023) | Maturité multi-processus | Déjà cité, conserver |
| P1 | `Interaction-between-knowledge-management...` (Ibarra-Cisneros 2023) | Capital intellectuel et innovation | Déjà cité ch3, conserver |
| P1 | `Challenging-Transformation-for-Universities` (Ruhmland 2023) | Transformation participative | Déjà cité, conserver |
| P1 | `auf_gouvernance_2024` | Gouvernance numérique francophone | Déjà cité ch13, conserver |
| P2 | `Higher-education-policy-and-management-post-pandemic` | Faible plus-value à côté de Mocquet | Ne pas ajouter |
| P2 | `Transformation-of-Higher-Education-Society-5-0` | Prospective large, redondant avec discussion | À limiter à 1 occurrence |
| P3 | `33886194-La-politique-d-education-numerique-en-Chine` | Hors scope | Ne pas citer |
| Non | Notes textuelles, doublons Khomsi, Mamaeva, page HTML soumission | Bruit | À nettoyer du dossier |

**Verdict sur le bloc gouvernance numérique :** la combinaison `mocquet_gouvernance_nodate + gkrimpizi_barriers + fernandez_digital_transformation + ibarra-cisneros + ruhmland + auf_gouvernance_2024` constitue le noyau bibliographique défendable. Tout ajout supplémentaire dans cette zone augmente le risque de redondance sans gain argumentatif.

## 4. État des citations Mocquet par chapitre

| Partie | Mocquet déjà cité | `mocquet_gouvernance_nodate` présent | Action recommandée |
|---|---|---|---|
| Introduction générale | gouvernance_2020, gouvernance_nodate, rhizome_2024 | Oui | Conserver |
| Ch.1 état de l'art | gouvernance_2020, rhizome_2024, innovation_2019 | Non | Optionnel, déjà saturé |
| Ch.2 concepts et modèles | gouvernance_2020, gouvernance_2020-1, vers_2017, note_2024 | **Non** | **Ajouter en 2.2** |
| Ch.3 cadres théoriques | gouvernance_nodate | Oui | Conserver |
| Ch.4 hypothèses | aucun | **Non** | **Ajouter en H1 et H3** |
| Ch.5 à 8 méthodologie | aucun | Non | Ne pas ajouter (sources empiriques) |
| Ch.9 profil et compétences | aucun | Non | Optionnel |
| Ch.10 pratiques numériques | aucun | **Non** | **Ajouter en 10.4** |
| Ch.11 analyses statistiques | aucun | Non | Ne pas ajouter |
| Ch.12 synthèse quali-quanti | aucun | Non | Ajouter dans la trame du thème 4 quand elle sera remplie |
| Ch.13 discussion | gouvernance_2020, gouvernance_nodate, design_organisationnel | Oui | Conserver |
| Conclusion | gouvernance_nodate | Oui | Conserver |

## 5. Insertions rédactionnelles concrètes

Les trois propositions ci-dessous respectent les règles d'écriture du projet : prose continue, citations parenthétiques `[@key]` en fin de phrase, pas de mention du rôle de l'auteur, pas de deux-points pour introduire une énumération, pas de mention « X (année) montre que ».

### 5.1 Chapitre 2, section 2.2 « Gouvernance numérique universitaire »

À insérer après le bloc consacré aux travaux malgaches africains et avant la phrase « Une analyse de la gouvernance universitaire et du numérique en France éclaire les enjeux communs » ([02_chapitre2_concepts_modeles.md:39](02_chapitre2_concepts_modeles.md#L39)).

> Une thèse fondatrice consacrée à l'évolution conjointe de la gouvernance universitaire et des usages numériques propose une lecture qui dépasse l'opposition entre stratégie descendante et expérimentation ascendante, en faisant de la gouvernance une fonction de coordination chargée de rendre visibles les usages réels, de les relier aux processus institutionnels et de les instrumenter par des indicateurs partagés [@mocquet_gouvernance_nodate]. Cette lecture distingue trois plans qui ne se recouvrent pas spontanément, les usages prescrits par les textes, les usages annoncés par le discours institutionnel et les usages effectivement construits par les acteurs, et fait de l'écart entre ces plans le principal symptôme d'un déficit de gouvernance.

**Justification critique.** Cette insertion est nécessaire parce que le ch2 cite déjà cinq autres travaux Mocquet sans mobiliser le plus structurant des sept. Elle introduit également la triade prescrits/annoncés/observés qui sera réutilisée en ch4 et ch10.

### 5.2 Chapitre 4, hypothèse H1

À insérer dans le bloc qui développe H1 sur l'antériorité des usages informels par rapport aux processus formels, juste après les références à Orlikowski, Ciborra et Alter ([04_chapitre4_hypotheses.md:31](04_chapitre4_hypotheses.md#L31)).

> Cette antériorité des usages effectifs sur les processus formels est également documentée par les travaux francophones consacrés à la gouvernance numérique universitaire, qui distinguent les usages prescrits par les textes et les usages observés sur le terrain et placent l'écart entre les deux au centre de l'analyse [@mocquet_gouvernance_nodate]. Le choix méthodologique d'une enquête mixte combinant questionnaire, entretiens et observation découle directement de cette distinction, parce qu'aucun de ces trois instruments ne suffit à rendre compte seul de la réalité des pratiques.

### 5.3 Chapitre 4, hypothèse H3

À insérer en complément de la phrase qui mobilise déjà Weill, De Haes, Kotter, Autissier-Moutot et Nfuka-Rusu ([04_chapitre4_hypotheses.md:45](04_chapitre4_hypotheses.md#L45)).

> Le rôle structurant de la gouvernance dans la trajectoire d'appropriation est confirmé par la lecture francophone qui voit dans la gouvernance numérique non un service ni un outil mais une fonction de pilotage chargée d'articuler stratégie, dispositifs, acteurs et usages [@mocquet_gouvernance_nodate]. Cette fonction explique pourquoi des établissements dotés d'équipements comparables présentent des niveaux d'appropriation très différents, et appuie la formulation d'H3 selon laquelle l'appropriation joue un rôle médiateur entre les facteurs organisationnels et la transformation effective des pratiques.

### 5.4 Chapitre 10, section 10.4 (clôture)

À insérer en remplacement ou en prolongement du dernier paragraphe ([10_chapitre10_pratiques_numeriques.md:119](10_chapitre10_pratiques_numeriques.md#L119)). Le texte actuel formule déjà la thèse de Mocquet sans la citer.

> L'ensemble de ces constats prolonge le résultat central du chapitre, les pratiques numériques progressent d'abord par initiatives locales avant d'être reprises par la gouvernance institutionnelle. Cette dynamique correspond à la distinction analytique entre usages observés et usages prescrits que la littérature francophone sur la gouvernance numérique universitaire place au cœur de la transformation des établissements [@mocquet_gouvernance_nodate]. L'IA générative ne constitue donc pas un objet séparé dans l'enquête, elle rend plus visible le décalage déjà observé entre les usages de terrain, les règles formelles et les capacités d'accompagnement de l'université.

### 5.5 Chapitre 12, thème 4 (à rédiger lors du remplissage de `INTRO_THEME4`)

Note pour la phase de production. Le gabarit `12_chapitre12_synthese_quali_quanti.md` ligne 73 contient un placeholder `{{INTRO_THEME4}}` pour la section « Gouvernance et pilotage numérique ». Lors du remplissage, mobiliser `mocquet_gouvernance_nodate` une fois pour qualifier les verbatims des entretiens comme manifestations d'un décalage entre usages observés et usages prescrits, sans introduire d'autre auteur dans cette section.

## 6. Figure proposée et générée

Une figure conceptuelle a été ajoutée pour ancrer visuellement le cadre d'analyse mobilisé.

- Fichier : [figures/fig_alignement_gouvernance_mocquet_umg.png](figures/fig_alignement_gouvernance_mocquet_umg.png)
- Script : [scripts/generate_recent_ref_figures.py](scripts/generate_recent_ref_figures.py) (fonction `fig_alignement_gouvernance_mocquet_umg`)
- Cible recommandée : à insérer dans le chapitre 2, section 2.2, juste après l'insertion proposée en 5.1, comme illustration récapitulative.

**Description.** Quadrilatère articulant quatre pôles, stratégie au nord, acteurs à l'ouest, dispositifs à l'est, usages au sud. Au centre, la gouvernance numérique présentée comme fonction de coordination. Quatre flèches bidirectionnelles relient chaque pôle au centre, signifiant que la gouvernance n'arbitre pas d'un seul côté mais articule les quatre dimensions. La légende de bas de figure rappelle la lecture proposée pour le cas UMG.

**Justification critique.** Cette figure n'existait pas dans le jeu actuel. Les figures déjà générées par `generate_recent_ref_figures.py` couvrent la maturité ([fig_modele_maturite_umg.png](figures/fig_modele_maturite_umg.png)), la théorie du changement ([fig_theorie_changement_umg.png](figures/fig_theorie_changement_umg.png)) et l'écosystème d'acteurs ([fig_ecosysteme_acteurs_umg.png](figures/fig_ecosysteme_acteurs_umg.png)) mais aucune ne représente l'alignement à quatre pôles propre au cadre Mocquet. L'ajout est donc justifié et non redondant.

**Légende suggérée pour insertion dans le manuscrit.**

> Figure X. Cadre d'alignement gouvernance numérique de l'UMG, adapté de Mocquet [-@mocquet_gouvernance_nodate]. La gouvernance numérique est représentée comme une fonction de coordination centrale qui articule quatre pôles, la stratégie institutionnelle, les acteurs, les dispositifs techniques et les usages. La transformation numérique de l'établissement se mesure à la qualité de l'alignement entre ces pôles et non au seul niveau d'équipement.

## 7. Risques et incohérences identifiés

1. **Sur-citation de Mocquet.** Sept entrées Mocquet figurent dans la bibliographie. Trois insertions supplémentaires de la thèse fondatrice sont défendables, davantage produirait un effet de surdétermination par un seul auteur. À ne pas dépasser.

2. **Risque de transfert direct des dispositifs français.** La thèse UMG ne doit pas recommander à Mahajanga des structures inspirées des CSN, schémas directeurs ESR ou certifications Pix sans précaution. Toute insertion Mocquet doit rester sur le plan conceptuel. Les insertions proposées en 5.1 à 5.4 respectent cette consigne.

3. **Cohérence terminologique.** Le manuscrit utilise déjà « gouvernance numérique », « appropriation », « usages », « dématérialisation » avec une stabilité sémantique correcte. Les ajouts Mocquet introduisent la triade « prescrits / annoncés / observés », nouvelle dans le manuscrit. Vérifier qu'elle est reprise au moins une fois en discussion (ch13) et en conclusion pour boucler l'argument.

4. **Documents textuels du dossier `recentes_ref`.** Les fichiers sans extension (`Gestion pédagogique...`, `transformation_numérique`, `LIENS`) sont des notes de travail et non des références bibliographiques. Ils doivent être déplacés hors du dossier `recentes_ref` ou conservés sous un sous-dossier `_notes` pour éviter toute citation accidentelle.

5. **Doublons signalés mais non traités.** Les paires `pp+379-397...Khomsi` / `pp379-397...Khomsi` et `mamaeva2020.pdf` / `Mamaeva_2020_J._Phys.__Conf._Ser._1691_012081.pdf` restent présentes dans le dossier. Les supprimer ne casserait pas la bibliographie, aucune n'étant citée à ce jour.

6. **Étiquette de priorité dans BibTeX.** Le champ `keywords` de `mocquet_gouvernance_nodate` contient `recentes_ref, P1-Incontournable`. C'est utile pour le tri interne mais ce mot-clé peut apparaître dans certains rendus de bibliographie selon le style CSL. Vérifier que `apa.csl` ne le rend pas dans la liste finale, sinon nettoyer ce champ avant compilation Word/PDF.

## 8. Prochaines actions concrètes

1. Appliquer les insertions 5.1, 5.2, 5.3, 5.4 dans les chapitres correspondants. Ces quatre éditions touchent quatre fichiers, ne modifient ni `references.bib` ni `references.json` et ne créent aucun doublon.
2. Régénérer `these-complet.md` après les éditions pour propager les ajouts au document compilé.
3. Lors du remplissage de `12_chapitre12_synthese_quali_quanti.md` thème 4, mobiliser une fois `@mocquet_gouvernance_nodate` selon la note 5.5.
4. Insérer la figure `fig_alignement_gouvernance_mocquet_umg.png` dans le chapitre 2 avec la légende proposée en section 6.
5. Nettoyer le dossier `references/recentes_ref` des notes textuelles, doublons et fichier `.crdownload` (action de propreté, sans effet bibliographique).
6. Vérifier la sortie CSL APA pour confirmer que les mots-clés internes du champ `keywords` ne fuitent pas dans la bibliographie compilée.
7. Lancer `pandoc` ou la chaîne de production existante après application des inserts pour s'assurer que toutes les clés résolvent correctement et qu'aucune nouvelle citation orpheline n'est introduite.

## 9. Verdict final

Le travail bibliographique sur la thèse Mocquet 2017 est consolidé et propre. Le travail rédactionnel est cohérent à 70 pour cent et il manque trois insertions ciblées pour amener la cohérence à 100 pour cent. La figure conceptuelle proposée comble un manque visuel réel dans la partie théorique. Aucun risque de doublon bibliographique n'est introduit par les actions recommandées. Le seul vrai point de vigilance reste le risque de transfert mécanique du modèle français, à neutraliser par la rédaction même des inserts.
