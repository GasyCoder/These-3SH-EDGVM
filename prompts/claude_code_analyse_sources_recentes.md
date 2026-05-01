# Analyse profonde des nouvelles sources, bibliographie, modèles et figures

Tu es Claude Code CLI lancé dans VSCode, dans le projet :

`/home/reinia/projects/theses`

Objectif général : analyser très profondément les nouvelles sources du dossier `references/recentes_ref`, consolider la bibliographie BibTeX/JSON, vérifier les liens web, produire une synthèse scientifique exploitable chapitre par chapitre, et proposer/créer des figures, modèles logiques et schémas cohérents avec la thèse.

Thèse :

**Gestion pédagogique et administrative face à la transformation numérique : Cas de l'Université de Mahajanga**

Auteur : BEZARA Roussel Florent  
Université : Université de Mahajanga  
École doctorale : EDGVM / EAD 7 - Sciences des Sociétés et Sciences de l'Homme  
Année : 2026

## Règles de travail

1. Ne détruis aucun fichier et ne supprime aucune source.
2. Ne remplace pas les chapitres sans produire d'abord un rapport clair.
3. Ne cite pas une source si ses métadonnées sont faibles ou non vérifiées.
4. Distingue toujours :
   - source scientifique citable ;
   - rapport institutionnel citable ;
   - source web de contexte ;
   - note de travail non citable ;
   - doublon ;
   - source faible à écarter.
5. Les fichiers texte dans `references/recentes_ref` sont des notes de travail, pas des sources à citer directement.
6. Les deux documents internes copiés dans `references/recentes_ref/_context_docs/` sont utiles pour comprendre le projet, mais ne doivent pas être cités dans la bibliographie scientifique.
7. Quand tu modifies un fichier, explique pourquoi et garde les modifications localisées.
8. Toute citation proposée dans les chapitres doit utiliser une clé BibTeX existante ou nouvellement créée.
9. Les figures doivent être utiles scientifiquement, pas décoratives.
10. Les sorties attendues doivent être en français académique, clair, naturel et cohérent avec la thèse.

## Fichiers déjà existants à lire en premier

Lis d'abord ces fichiers pour comprendre le projet :

- `README.md`
- `00_introduction_generale.md`
- `01_chapitre1_etat_art.md`
- `02_chapitre2_concepts_modeles.md`
- `03_chapitre3_cadres_theoriques.md`
- `04_chapitre4_hypotheses.md`
- `06_chapitre6_terrain.md`
- `09_chapitre9_profil_descriptif.md`
- `10_chapitre10_pratiques_numeriques.md`
- `12_chapitre12_synthese_quali_quanti.md`
- `13_partie4_discussion.md`
- `14_conclusion_generale.md`

Lis ensuite les fichiers de suivi déjà créés :

- `reports/analyse_references_recentes.md`
- `reports/import_references_recentes.md`
- `references/recentes_ref_index.json`
- `scripts/import_recent_refs.py`
- `references/references_with_files_bib/references.bib`
- `references/references.json`

## Phase 1 - Audit bibliographique approfondi

Analyse toutes les entrées importées depuis `recentes_ref_import_2026-04-30`.

Produis :

`reports/audit_bibliographie_recentes_ref.md`

Ce rapport doit contenir :

1. Nombre total d'entrées ajoutées.
2. Liste des entrées `P1-Incontournable`.
3. Liste des entrées `P2-Important`.
4. Liste des entrées `P3-Secondaire`.
5. Liste des doublons.
6. Liste des entrées avec métadonnées faibles.
7. Liste des entrées à corriger dans BibTeX.
8. Liste des entrées à ne jamais citer.
9. Liste des entrées à mobiliser chapitre par chapitre.

Critères d'évaluation :

- proximité avec l'objet de la thèse ;
- solidité scientifique ;
- actualité ;
- présence d'un terrain Madagascar/Afrique/francophonie ;
- lien avec gestion pédagogique ;
- lien avec gestion administrative ;
- lien avec gouvernance numérique ;
- lien avec appropriation ;
- lien avec compétences numériques ;
- lien avec méthodologie ou modèle conceptuel.

## Phase 2 - Vérification des liens web

Le fichier `references/recentes_ref/LIENS` contient 27 URL.

Tu dois :

1. Ouvrir chaque lien si l'accès web est disponible.
2. Extraire titre, auteur ou organisme, date de publication, site, URL propre, date de consultation.
3. Évaluer la fiabilité.
4. Classer chaque lien :
   - `À citer`
   - `Contexte seulement`
   - `À écarter`
   - `Inaccessible`
5. Ne garder comme références que les liens fiables, pertinents et datés.

Produis :

- `reports/analyse_liens_web.md`
- `references/recentes_ref_liens_valides.json`
- si pertinent, ajoute les liens fiables dans :
  - `references/references_with_files_bib/references.bib`
  - `references/references.json`

Les liens web doivent être ajoutés avec un champ du type :

```bibtex
@misc{cle_propre_annee,
  title = {...},
  author = {{Organisme ou Auteur}},
  year = {...},
  url = {...},
  urldate = {2026-04-30},
  keywords = {liens_web, Madagascar, transformation numérique, P2-Important},
  note = {Source web vérifiée depuis references/recentes_ref/LIENS}
}
```

N'ajoute pas les liens douteux, les pages commerciales sans auteur, ou les pages sans date fiable dans la bibliographie principale.

## Phase 3 - Correction BibTeX/JSON

À partir de l'audit, corrige les métadonnées faibles des sources vraiment utiles.

Priorité de correction :

1. Sources `P1-Incontournable`.
2. Sources `P2-Important` utilisées dans une figure ou un chapitre.
3. Liens web validés.

Ne perds pas les champs `file`, `keywords`, `note`, `source`, `priority`, `citable`.

Produis :

- `reports/corrections_bibtex_recentes_ref.md`

Le rapport doit indiquer :

- clés corrigées ;
- champs corrigés ;
- justification ;
- sources encore à vérifier manuellement.

## Phase 4 - Synthèse scientifique profonde

Produis :

`reports/synthese_profonde_sources_recentes.md`

Cette synthèse doit être beaucoup plus analytique qu'une simple liste de sources.

Structure demandée :

1. Cartographie des axes de littérature.
2. Ce que les sources confirment dans la thèse.
3. Ce que les sources nuancent.
4. Ce que les sources ajoutent de nouveau.
5. Tensions théoriques :
   - outil vs organisation ;
   - numérisation vs transformation ;
   - centralisation vs autonomie locale ;
   - plan stratégique vs bricolage des acteurs ;
   - équipement vs appropriation ;
   - pédagogie numérique vs gestion administrative ;
   - innovation prescrite vs usages réels.
6. Cadres théoriques renforcés :
   - TAM/UTAUT ;
   - appropriation ;
   - sociotechnique ;
   - gouvernance IT ;
   - institutionnalisation ;
   - design-reality gap ;
   - maturité numérique ;
   - capacités organisationnelles.
7. Apports spécifiques pour Madagascar et l'UMG.
8. Apports pour les recommandations.
9. Lacunes restantes.

Chaque argument important doit être rattaché à des sources précises avec clés BibTeX.

## Phase 5 - Plan d'intégration chapitre par chapitre

Produis :

`reports/plan_integration_sources_recentes_chapitres.md`

Pour chaque chapitre, indique :

- sources à ajouter ;
- paragraphe ou section concernée ;
- idée exacte à renforcer ;
- phrase de transition proposée ;
- risque de redondance ;
- niveau de priorité.

Chapitres concernés :

- Introduction générale ;
- Chapitre 1 : état de l'art ;
- Chapitre 2 : concepts et modèles ;
- Chapitre 3 : cadres théoriques ;
- Chapitre 4 : hypothèses ;
- Chapitre 6 : terrain ;
- Chapitre 7 : matériels ;
- Chapitre 8 : méthodes ;
- Chapitre 9 : compétences numériques ;
- Chapitre 10 : pratiques numériques ;
- Chapitre 11 : interprétation des résultats ;
- Chapitre 12 : synthèse quali/quanti ;
- Discussion ;
- Conclusion.

## Phase 6 - Création de figures et modèles

Créer davantage de figures, mais uniquement si elles apportent une valeur scientifique.

Produire au minimum ces fichiers Mermaid :

1. `diagrams/mermaid/fig13_ecosysteme_transformation_umg.mmd`  
   Écosystème des acteurs : MESUPRES, UMG, Direction TIC, établissements, scolarités, enseignants, agents administratifs, étudiants, partenaires AUF/PNUD/AFD.

2. `diagrams/mermaid/fig14_theorie_changement_numerique_umg.mmd`  
   Théorie du changement : intrants -> activités -> sorties -> effets -> impacts.

3. `diagrams/mermaid/fig15_modele_maturite_numerique_umg.mmd`  
   Modèle de maturité : amorçage, structuration, intégration, pilotage, transformation.

4. `diagrams/mermaid/fig16_design_reality_gap_umg.mmd`  
   Écart entre stratégie numérique prescrite et pratiques réelles de terrain.

5. `diagrams/mermaid/fig17_modele_gouvernance_support_agile.mmd`  
   Modèle de support agile : responsables TIC de proximité, direction TIC centrale, product owners, remontée des besoins, cycles test-learn.

6. `diagrams/mermaid/fig18_pipeline_donnees_pedago_admin.mmd`  
   Flux de données : inscription, scolarité, notes, examens, diplômes, RH, finances, archivage, sauvegarde.

Produire aussi des figures PNG avec Python si possible :

1. `figures/fig_matrice_sources_chapitres.png`  
   Heatmap sources x chapitres.

2. `figures/fig_priorites_sources_recentes.png`  
   Répartition P1/P2/P3/non citables.

3. `figures/fig_modele_maturite_umg.png`  
   Modèle visuel de maturité numérique UMG.

4. `figures/fig_theorie_changement_umg.png`  
   Théorie du changement sous forme lisible.

5. `figures/fig_ecosysteme_acteurs_umg.png`  
   Carte d'acteurs.

6. `figures/fig_sources_axes_thematiques.png`  
   Axes thématiques : gouvernance, pédagogie, administration, compétences, IA, Madagascar, Afrique, méthodologie.

Si tu crées un script, le nommer :

`scripts/generate_recent_ref_figures.py`

Le script doit être relançable et ne doit pas casser les figures existantes.

Produire aussi :

`reports/figures_sources_recentes.md`

Ce rapport doit expliquer :

- objectif de chaque figure ;
- sources utilisées ;
- chapitre d'insertion recommandé ;
- légende proposée ;
- limites de la figure.

## Phase 7 - Modèles logiques à proposer dans la thèse

Produis :

`reports/modeles_logiques_recommandes.md`

Inclure au moins :

1. Modèle conceptuel enrichi :
   - facteurs organisationnels ;
   - infrastructure ;
   - compétences ;
   - appropriation ;
   - pratiques pédagogiques ;
   - pratiques administratives ;
   - gouvernance ;
   - qualité perçue ;
   - traçabilité.

2. Modèle de gouvernance numérique UMG :
   - comité stratégique ;
   - direction TIC ;
   - responsables TIC de proximité ;
   - référents pédagogiques ;
   - responsables scolarité ;
   - usagers ;
   - partenaires.

3. Modèle de maturité numérique :
   - niveau 1 : usages dispersés ;
   - niveau 2 : coordination minimale ;
   - niveau 3 : processus documentés ;
   - niveau 4 : systèmes interopérables ;
   - niveau 5 : pilotage par les données.

4. Modèle d'appropriation :
   - exposition ;
   - expérimentation ;
   - routinisation ;
   - adaptation ;
   - institutionnalisation.

5. Modèle de transformation administrative :
   - dématérialisation ;
   - traçabilité ;
   - interopérabilité ;
   - sécurité ;
   - pilotage.

Pour chaque modèle :

- donner un schéma logique ;
- donner les variables ;
- donner les sources associées ;
- dire dans quel chapitre l'insérer ;
- proposer une légende académique.

## Phase 8 - Proposition d'intégration rédactionnelle

Ne réécris pas toute la thèse sans validation.

Produis d'abord :

`reports/patchs_redactionnels_proposes_sources_recentes.md`

Ce fichier doit proposer :

- passages à insérer ;
- chapitre et section ;
- citations BibTeX ;
- justification ;
- niveau de priorité.

Ensuite, si les modifications sont sûres et peu invasives, tu peux appliquer seulement les ajouts les plus importants dans :

- `00_introduction_generale.md`
- `01_chapitre1_etat_art.md`
- `02_chapitre2_concepts_modeles.md`
- `03_chapitre3_cadres_theoriques.md`
- `06_chapitre6_terrain.md`
- `10_chapitre10_pratiques_numeriques.md`
- `13_partie4_discussion.md`

Ne modifie pas les résultats statistiques si les données ne changent pas.

## Phase 9 - Vérification finale

Après modifications :

1. Vérifie que `references/references.json` est un JSON valide.
2. Vérifie que les clés BibTeX sont uniques.
3. Vérifie que les citations ajoutées existent dans le BibTeX.
4. Vérifie que les figures PNG sont créées.
5. Vérifie que les fichiers Mermaid sont lisibles.
6. Produis un rapport final :

`reports/bilan_final_sources_recentes_figures.md`

Ce rapport doit contenir :

- fichiers modifiés ;
- sources ajoutées ;
- sources rejetées ;
- figures créées ;
- modèles créés ;
- citations proposées ;
- limites ;
- prochaines décisions à prendre par le doctorant.

## Commandes utiles

Utilise `rg` pour rechercher rapidement.

Exemples :

```bash
rg -n "recentes_ref_import_2026-04-30" references/references_with_files_bib/references.bib
python3 -m json.tool references/references.json >/dev/null
python3 -m json.tool references/recentes_ref_index.json >/dev/null
python3 scripts/import_recent_refs.py --apply
python3 scripts/generate_recent_ref_figures.py
```

## Résultat attendu

À la fin, le projet doit contenir :

- une bibliographie plus propre ;
- un index IA complet ;
- une analyse profonde des nouvelles sources ;
- une analyse des liens web ;
- un plan d'intégration chapitre par chapitre ;
- plusieurs modèles logiques ;
- plusieurs figures Mermaid et PNG ;
- un rapport final clair.

Important : travaille comme un assistant de recherche doctoral, pas comme un simple outil de résumé. L'objectif est de renforcer la cohérence scientifique de la thèse, pas d'empiler des références.
