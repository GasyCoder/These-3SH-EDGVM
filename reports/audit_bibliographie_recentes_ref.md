# Audit bibliographique approfondi des références récentes

Date : 2026-04-30
Source d'import : `recentes_ref_import_2026-04-30`
Index machine : `references/recentes_ref_index.json`
Cible BibTeX : `references/references_with_files_bib/references.bib`
Cible JSON : `references/references.json`
Auteur de la thèse : BEZARA Roussel Florent (Université de Mahajanga, EDGVM)

## 1. Volumétrie

| Indicateur | Valeur |
|---|---|
| Fichiers indexés dans `recentes_ref_index.json` | 93 |
| Entrées BibTeX importées entre marqueurs `recentes_ref_import_2026-04-30` | 76 |
| Doublons bibliographiques détectés (déjà présents ou identiques) | 8 |
| Documents non citables ou contexte interne | 9 |
| Liens web à vérifier (`references/recentes_ref/LIENS`) | 27 |
| Total entrées BibTeX du projet (toutes périodes) | 389 |
| P1-Incontournable (corpus récent) | 23 |
| P2-Important (corpus récent) | 28 |
| P3-Secondaire (corpus récent) | 40 |
| Bibliographic-status `manual-reviewed` | 27 |
| Bibliographic-status `doi-verified-crossref` | 25 |
| Bibliographic-status `machine-extracted` (à corriger en priorité) | 41 |

L'audit confirme que le corpus est dense, mais que près d'un tiers des fiches reste à fiabiliser avant toute citation forte. La priorité est de transformer les entrées `machine-extracted` de niveau P1 et P2 en entrées `manual-reviewed`.

## 2. Critères d'évaluation appliqués

Chaque entrée a été pondérée selon dix axes, conformes au canevas du prompt :

1. Proximité avec l'objet de la thèse (gestion pédagogique et administrative face à la transformation numérique).
2. Solidité scientifique (revue à comité de lecture, éditeur reconnu, méthodologie explicite).
3. Actualité (priorité aux travaux 2018–2026, sauf pour les sources fondatrices indispensables).
4. Présence d'un terrain Madagascar / Afrique / francophonie.
5. Lien avec la gestion pédagogique universitaire.
6. Lien avec la gestion administrative universitaire.
7. Lien avec la gouvernance numérique institutionnelle.
8. Lien avec l'appropriation et les pratiques.
9. Lien avec les compétences numériques et la formation.
10. Lien avec une méthodologie ou un modèle conceptuel mobilisable.

Le verdict combine ces axes en quatre statuts opérationnels : `P1-Incontournable`, `P2-Important`, `P3-Secondaire`, `Non citable`.

## 3. Liste des entrées P1-Incontournable

Ces vingt-trois entrées doivent constituer le socle de citation des chapitres clés. Elles couvrent Madagascar, l'Afrique francophone, la maturité numérique, la gouvernance, les barrières et les modèles d'appropriation.

| Clé BibTeX | Titre court | Statut métadonnées | Axes principaux |
|---|---|---|---|
| `rakotovao_enjeux_et_defis_de_l_enseign_2024` | Enjeux et défis de l'enseignement supérieur à Madagascar | manual-reviewed | Madagascar, état de l'art, gouvernance |
| `tmte_digitalisation_in_higher_edu_2019` | Digitalisation in higher education : mapping institutional approaches | doi-verified-crossref | Maturité, modèles institutionnels |
| `ramangason_gestion_de_l_implementation_2024` | Gestion de l'implémentation du LMD à Madagascar | manual-reviewed | Madagascar, gouvernance pédagogique |
| `aina_beyond_reforms_the_politics_2010` | Beyond Reforms : transformation des universités africaines | manual-reviewed | Afrique, politiques, transformation |
| `andriamparany_les_campus_numeriques_franco_2008` | Campus numériques francophones AUF / Madagascar | manual-reviewed | Madagascar, AUF, historique |
| `auf_projet_de_deploiement_du_pgi_2014` | Déploiement PGI Cocktail à Madagascar | manual-reviewed | Madagascar, administration, ERP |
| `gkrimpizi_barriers_to_digital_transfor_2022` | Barriers to digital transformation in HEIs | doi-verified-crossref | Barrières, organisation, modèle |
| `mocquet_design_organisationnel_du_nu_2015` | Design organisationnel du numérique universitaire | manual-reviewed | Gouvernance, schéma directeur, agilité |
| `mukul_digital_transformation_in_ed_2023` | Digital transformation in education : Education 4.0 | doi-verified-crossref | Revue systématique, pédagogie 4.0 |
| `pnud_madagascar_digital_readiness_2025` | Madagascar Digital Readiness Assessment | manual-reviewed | Madagascar, infrastructures, politique |
| `gunga_facing_the_challenges_of_e-l_2007` | E-learning challenges in African universities | manual-reviewed | Afrique, e-learning, organisation |
| `ibarra-cisneros_interaction_between_knowledg_2023` | Knowledge management, capital intellectuel, innovation | manual-reviewed | Cadre théorique, gouvernance |
| `mocquet_la_gouvernance_universitaire_2014` (clé existante) | Gouvernance universitaire et usages du numérique | manual-reviewed | Gouvernance, usages |
| `mesupres_annuaire_statistique_2010-20_2011` | Annuaire statistique MESUPRES 2010-2011 | manual-reviewed | Madagascar, données chiffrées |
| `mesupres_l_enseignement_superieur_et_2022` | MESUPRES en chiffres | manual-reviewed | Madagascar, données chiffrées |
| `mesupres_indicateurs_de_l_enseignemen_2018` | Indicateurs MESUPRES | manual-reviewed | Madagascar, indicateurs |
| `obanya_a_three-pronged_approach_to_1998` | A three-pronged approach to transforming African universities | manual-reviewed | Afrique, fondateur |
| `Quelle_gestion_des_ressources_educatives` (à régulariser) | Gestion des ressources éducatives, enseignants de sciences | manual-reviewed | Madagascar, bricolage, ressources |
| `rafanomezantsoa_conceptions_de_l_enseignemen_2024` | Conceptions et pratiques pédagogiques à Madagascar | manual-reviewed | Madagascar, pédagogie supérieure |
| `fernandez_digital_transformation_initi_2023` | Multivocal review of DT initiatives in HEIs | doi-verified-crossref | Modèle, revue systématique |
| `mesupres-dtic_mission_d_expertise-conseil_2011` | TdR Mission Laforgue : schéma directeur réseaux universitaires | manual-reviewed | Madagascar, infrastructure, gouvernance |
| `Transformation_digitale_Maroc` (à clé canonique) | Transformation digitale et ES au Maroc | manual-reviewed | Comparaison francophone, agilité |
| `aalst_digital_transformation_in_high_2024` (à confirmer) | Digital Transformation in Higher Education | doi-verified-crossref | Modèle DT |

Note opérationnelle : trois clés P1 méritent une harmonisation pour qu'aucune ne reste implicite. Voir Phase 3 ci-après.

## 4. Liste des entrées P2-Important

Vingt-huit entrées à mobilisation ciblée. Elles complètent un argument, mais ne portent pas un chapitre. Leur usage doit être limité à un ou deux passages bien choisis.

| Clé BibTeX | Titre court | Statut métadonnées | Axes principaux |
|---|---|---|---|
| `idbenssi_digitalisation_et_performanc_2022` | Digitalisation et performance ES, Maroc | manual-reviewed | Maroc, performance |
| `becirovic_digital_pedagogy_the_use_of_2023` | Digital Pedagogy | manual-reviewed | Pédagogie numérique |
| `bouterraka_approches_pedagogiques_et_in_2025` | Génération Z, technologies émergentes | manual-reviewed | Étudiants, usages |
| `ruhmland_challenging_transformation_2023` | Challenging Transformation | doi-verified-crossref | Gouvernance participative |
| `ayad_said_innovation_et_apprentissage_2024` | Innovation, ESR Mayotte | machine-extracted | Comparaison océan Indien |
| `knoblauch_digital_project-based_learni_2022` | Project-based learning ES | doi-verified-crossref | Pédagogie projet |
| `khaldi_gamification_of_e-learning_i_2023` | Gamification e-learning | doi-verified-crossref | Engagement, e-learning |
| `mushtaha_the_challenges_and_opportuni_2022` | Online learning, ingénierie | manual-reviewed | COVID, hybride |
| `struthers_the_impact_of_covid-19_on_hi_2022` | COVID-19 et ES | doi-verified-crossref | Pédagogie de crise |
| `nurhas_understanding_the_challenges_2022` | Rapid DT COVID-19 | doi-verified-crossref | Crise, transformation |
| `wende_online_lectures_x2013_strate_2020` | Online lectures strategies | doi-verified-crossref | Médias avancés |
| `yang_turn_crisis_into_opportunity_2021` | Crise, opportunité, université chinoise | doi-verified-crossref | COVID, retour d'expérience |
| `guo_accelerated_transformation_d_2020` | Designing global online HE | doi-verified-crossref | Modèle international |
| `mamaeva_journal_of_physics_conferenc_2020` | DT systèmes ES | doi-verified-crossref | Modèle, méthodologie |
| `nguyen_higher_education_policy_and_2023` | HE policy post-pandemic | manual-reviewed | Politique post-pandémie |
| `abu_talib_analytical_study_on_the_impa_2021` | Tech impact, COVID | doi-verified-crossref | Revue systématique |
| `tianarivelo_utilisation_des_tic_par_les_2023` | TIC enseignants Analamanga | manual-reviewed | Madagascar secondaire |
| `arrete-31122_2018-_ministere_de_lenseignement_s_2018` | Arrêté 31122/2018 ESP | machine-extracted | Cadre réglementaire |
| `tdr-ami-35_pdf_presidence_de_la_republique_2023` | TdR programme compétences numériques | machine-extracted | Madagascar, compétences |
| `mamy_rapport_intermediaire_detail_2014` | Rapport intermédiaire fonds compétitif | machine-extracted | Madagascar, innovation ES |
| `383719fre_pdf_leadership_du_ministere_2022` | Réponse éducative Madagascar (UNESCO) | machine-extracted | Madagascar, urgence |
| `ameliorer_leducati_ameliorer_leducation_scienti_2018` | Projet AFD ACCESMAD | machine-extracted | Madagascar, AFD |
| `transformation-of-_transformation_of_higher_edu_nodate` | Society 5.0 et HE | machine-extracted | Prospective |
| `1385-Article Text` (doublon zenodo.18145528) | Article Maroc/performance | doublon | À fusionner |
| `Khomsi_pp379-397_2025` | Khomsi 2025 | machine-extracted | Maroc, performance |
| `s_soufiani_revue_linguistique_et_refere_2012` | Humanités numériques Ibn Tofaïl | machine-extracted | Maroc, humanités |
| `alain_carayon_x_girod_projet_mades_2010` | Projet MADES, présentation LMD | machine-extracted | Madagascar, LMD |
| `auf_irenala_reseau_renasup_*` (à créer si nécessaire) | Réseau ReNaSup-Madagascar | à compléter | Madagascar, réseau |

## 5. Liste des entrées P3-Secondaire

Quarante entrées. Conserver dans le BibTeX comme contexte, ne pas citer dans les chapitres centraux. Usage possible en notes de bas de page ou pour balayer un panorama.

Catégories dominantes :

- Pédagogie numérique généraliste hors enseignement supérieur.
- Humanités numériques et SHS périphériques.
- Rapports gouvernementaux étrangers (Chine, Cameroun) anciens.
- Innovation industrielle (automobile) hors ESR.
- Études sur le secondaire ou les jeunes (Picardie, collégiens).
- Documents anciens (UNESCO 1986, Becchetti-Bizot 2012, Carayon-Girod 2010 partiel).
- Présentations et actes courts sans articulation théorique forte.

Liste exhaustive (clés BibTeX) :

```
124000169_pdf_apprendre_autrement_a_lere_d_2012
2015_06_pedagogie_azwaw_djebara_et_danielle_du_2015
2406.11861v1 (déjà fusionné via DOI 10.52358/mm.vi17.392)
33886194-La-politique-d-education-numerique-en-Chine.pdf -> zhang_miaojing_la_politique_de_numerisation_2010
50-2109-ER-Rep-sociales-numerique-en-education-1.pdf -> conseil_superieur_discours_imaginaires_et_repr_2020
74780_LIU_2018_archivage.pdf -> tiphaine_liu_les_formations_a_l_innovatio_2018
827612333-Cours-Partie-1-Digitalisation-Cameroun.pdf -> 827612333-cours-pa_republique_du_cameroun_2019
978-3-030-56316-5.pdf -> 978-3-030-56316-5_remus_pricopie_editors_2020
Accelerating-Digital-Transformation.pdf -> accelerating-digit_jan_bosch_jan_carlson_2022
becchetti-bizot-2012... -> becchetti-bizot_la_question_du_numerique_enj_2012
BIGOT_Jean-Edouard_Thèse_2018.pdf -> jean-edouard_bigot_instruments_pratiques_et_enj_2018
unesco_regional_of_case_studies_on_higher_educa_1986 (UNESCO 1986)
document_signe_de_document_signe_de_l_aide-mem_nodate
djistera_pobrane_z_czasopisma_annales_2019
fra19rapham1473_pd_tableau_01_types_doutils_tic_nodate
Gestion pédagogique et administrative... (note de travail)
Gestion universitaire (pédagogie_administrative)... (note de travail)
LIENS (note de travail)
Soumissions _ Revue MOT.html (page de soumission)
transformation numérique de l'enseignement supérieur (note)
transformation_numérique (note)
managing-and-implementing-the-digital-transformation-2022.pdf (généraliste)
information-techno_iso_15930_-_electronic_docum_1995 (ISO PDF/X)
n31-09-le_role_de_african_scientific_journal_2025 (revue à vérifier)
zakaria_ezzarzari_volume_6_issue_2_2025_pp_379_2025 (Khomsi à fusionner)
yann_numerique_s_defis_enjeux_et_2009 (isdm37)
menut_victoire_lenseignement_superieur_a_ma_2009 (note)
la-transformation-_vol_23_n01_juin_2024_pp50-_7_2024 (vérification)
igaenr-rapport-201_pedagogiques_numeriques_2018 (rapport français)
psalembier_shst2013_v_1_0_1996 (SHS)
lenay_pour_une_recherche_technolog_2014 (SHS)
bourdeloie_ce_que_le_numerique_fait_aux_2014 (SHS)
kamal_hmidan_l_education_face_a_la_cultur_2020 (collégiens Picardie)
sous_la_direction_le_defi_de_l_innovation_soci_nodate (innovation sociale)
dutertre_de_la_transformation_numeriq_2019 (automobile)
vryzas_technologie_culture_et_educa_2011 (général)
transition_numeriq_transition_numerique_et_prat_2019 (général)
world_bank_group_world_bank_document_2024 (à vérifier titre)
.xdp-Non confirmé 817308.crdownload-ZOE44p (fichier corrompu)
```

## 6. Doublons confirmés

| Source en double | Clé conservée | Action |
|---|---|---|
| `pp+379-397+V005IS10N002081+Yassine+Khomsi_compressed.pdf` | `zakaria_ezzarzari_volume_6_issue_2_2025_pp_379_2025` | Garder une seule copie ; fusionner le titre exact (Khomsi 2025). |
| `mamaeva2020.pdf` vs `Mamaeva_2020_J._Phys.__Conf._Ser._1691_012081.pdf` | `mamaeva_journal_of_physics_conferenc_2020` | Une seule entrée, nettoyer le file path. |
| `2406.11861v1.pdf` (DOI 10.52358/mm.vi17.392) | Entrée déjà existante | Marquer comme doublon dans index. |
| `1385-Article Text-2440-1-10-20260104.pdf` (DOI 10.5281/zenodo.18145528) | Entrée déjà existante | Doublon ; harmoniser. |
| `benavides2020.pdf` (DOI 10.3390/s20113291) | Entrée existante (déjà cité dans la thèse) | Pas de nouvelle insertion. |
| `Quelle_gestion_des_ressources_educatives_par_les_e.pdf` | Clé existante (Rabesahala-Rabodondrana) | Conserver clé existante, vérifier file. |
| `Transformation+digitae+et+enseignement+supérieur+au+Maroc.pdf` | Clé existante | Conserver clé existante. |
| `La_gouvernance_universitaire_et_levoluti_IMPORTANT.pdf` | `mocquet_la_gouvernance_universitaire_2014` (clé existante) | Conserver. |

## 7. Entrées avec métadonnées faibles à corriger en BibTeX

Vingt entrées au statut `machine-extracted` méritent une réécriture manuelle des champs. Priorité absolue P1/P2.

### Priorité absolue (P1 ou P2 fortement utilisées)

| Clé actuelle | Problème | Correction nécessaire |
|---|---|---|
| `383719fre_pdf_leadership_du_ministere_2022` | Titre tronqué « leadership du ministère » | Réécrire en « Réponse éducative à la COVID-19 à Madagascar : leadership du ministère et adaptations » avec auteur institutionnel UNESCO/MEN. |
| `ameliorer_leducati_ameliorer_leducation_scienti_2018` | Titre redondant | Réécrire « Améliorer l'éducation scientifique à Madagascar grâce au numérique » ; auteur AFD ; type @misc avec URL et urldate. |
| `arrete-31122_2018-_ministere_de_lenseignement_s_2018` | Titre = ministère seulement | Réécrire « Arrêté n° 31122/2018-MESUPRES autorisant l'ouverture des établissements d'enseignement supérieur privés » ; auteur Ministère. |
| `ayad_said_innovation_et_apprentissage_2024` | Titre court | Compléter « Innovation et apprentissage dans la transformation numérique de l'ESR : le cas de l'Université de Mayotte » ; type @inproceedings (SFSIC). |
| `tdr-ami-35_pdf_presidence_de_la_republique_2023` | Titre = présidence | Réécrire « Termes de référence AMI n° 35/2023 : programme national de formation aux compétences numériques » ; auteur Présidence de la République de Madagascar. |
| `mamy_rapport_intermediaire_detail_2014` | Titre vague | Réécrire « Rapport intermédiaire détaillé : fonds compétitif d'innovation pour l'enseignement supérieur à Madagascar » ; auteur MESUPRES / Banque mondiale. |
| `alain_carayon_x_girod_projet_mades_2010` | Titre = X. GIROD - Projet MADES | Réécrire « Projet MADES : présentation du déploiement du système LMD à Madagascar » ; auteurs Carayon A., Girod X. |
| `auf_projet_de_deploiement_du_pgi_2014` | Auteur générique « auf » | Préciser « Agence universitaire de la Francophonie ; iRENALA » ; conserver titre. |
| `mesupres_annuaire_statistique_2010-20_2011` | Auteur sigle | Préciser « Ministère de l'Enseignement supérieur et de la Recherche scientifique de Madagascar » ; ajouter `urldate` si web. |
| `mesupres_l_enseignement_superieur_et_2022` | Auteur sigle | Idem. |
| `mesupres_indicateurs_de_l_enseignemen_2018` | Auteur sigle | Idem. |
| `idbenssi_digitalisation_et_performanc_2022` | Champs partiels | Ajouter journal exact, volume, pages, DOI Zenodo si présent. |
| `Khomsi_pp379-397_2025` (doublons) | Titre = Volume 6, Issue 2 | Réécrire « Quelle stratégie de transformation digitale pour les universités marocaines ? » ; auteur Khomsi Y. |
| `transformation-of-_transformation_of_higher_edu_nodate` | Year nodate, auteur vague | Compléter avec titre exact, éditeur Springer, année 2024. |
| `s_soufiani_revue_linguistique_et_refere_2012` | Titre = revue | Réécrire « Humanités numériques et enseignement à l'Université Ibn Tofaïl » ; auteur Saadsoufiani. |
| `world_bank_group_world_bank_document_2024` | Titre = World Bank Document | Réécrire selon contenu PDF (P16941317...). |
| `n31-09-le_role_de_african_scientific_journal_2025` | Titre = nom de revue | Réécrire « Le rôle de l'enseignant à l'ère numérique : analyse théorique appliquée au contexte universitaire marocain ». |
| `la-transformation-_vol_23_n01_juin_2024_pp50-_7_2024` | Titre = numéro de volume | Réécrire avec titre exact « La transformation digitale de l'université : nouveaux outils, modes de travail et compétences ». |
| `mocquet_design_organisationnel_du_nu_2015` | Vérifier année | Mocquet (2015) ou (2014) ; harmoniser avec entrée gouvernance universitaire. |
| `unesco_regional_of_case_studies_on_higher_educa_1986` | Type = misc, auteur tronqué | Reformer avec UNESCO Regional Office, série Educafrica. |

### Priorité moyenne (P3 mais conservées)

| Clé actuelle | Action |
|---|---|
| `zhang_miaojing_la_politique_de_numerisation_2010` | Compléter titre « La politique de numérisation de l'éducation en Chine ». |
| `tiphaine_liu_les_formations_a_l_innovatio_2018` | Préciser type @phdthesis, école. |
| `jean-edouard_bigot_instruments_pratiques_et_enj_2018` | @phdthesis, UTC. |
| `978-3-030-56316-5_remus_pricopie_editors_2020` | Titre exact, éditeur Springer, ISBN. |
| `accelerating-digit_jan_bosch_jan_carlson_2022` | Titre exact, éditeur Springer. |
| `2015_06_pedagogie_azwaw_djebara_et_danielle_du_2015` | Sénat / CESE France, titre rapport. |
| `124000169_pdf_apprendre_autrement_a_lere_d_2012` | Apprendre autrement, France, ministère. |
| `igaenr-rapport-201_pedagogiques_numeriques_2018` | IGAENR rapport 2018-049. |
| `information-techno_iso_15930_-_electronic_docum_1995` | À supprimer ou requalifier (norme ISO non liée). |
| `827612333-cours-pa_republique_du_cameroun_2019` | Cours Kenlack, université, contexte. |

## 8. Entrées à ne jamais citer

| Fichier / Clé | Raison |
|---|---|
| `.xdp-Non confirmé 817308.crdownload-ZOE44p` | Téléchargement corrompu. |
| `_context_docs/MON-PRESENTATION-FLORENT-D1-2025-2026-EDGVM-FINALE.pptx` | Document interne du doctorant. |
| `_context_docs/PROJET-THESE-DOCTORAT-FLORENT-BEZARA-V6.0.pdf` | Document interne du doctorant. |
| `Gestion pédagogique et administrative...` (note texte sans extension) | Note de travail. |
| `Gestion universitaire (pédagogie_administrative)...` (note texte) | Note de travail. |
| `transformation numérique de l'enseignement supérieur` (note texte) | Note de travail. |
| `transformation_numérique` (note texte) | Note de travail. |
| `LIENS` (note texte) | Liste de liens, pas une source. |
| `Soumissions _ Revue Management des organisations et des territoires.html` | Page d'accueil de revue, sans contenu citable. |
| `information-techno_iso_15930_-_electronic_docum_1995` | Spécification ISO PDF/X, hors objet. |

Ces fichiers restent dans `recentes_ref_index.json` à des fins de traçabilité, mais avec `citable: false` et un statut explicite « contexte interne » ou « note de travail ».

## 9. Mobilisation chapitre par chapitre

| Chapitre | Entrées P1 prioritaires | Entrées P2 d'appoint | Verdict |
|---|---|---|---|
| Introduction générale | `pnud_madagascar_digital_readiness_2025`, `rakotovao_enjeux_et_defis_de_l_enseign_2024`, `mesupres_l_enseignement_superieur_et_2022`, `auf_projet_de_deploiement_du_pgi_2014`, `mesupres-dtic_mission_d_expertise-conseil_2011` | `383719fre_pdf_leadership_du_ministere_2022`, `ameliorer_leducati_2018` | Renforcer le contexte national et l'urgence empirique. |
| Chapitre 1 — État de l'art | `gkrimpizi_barriers_to_digital_transfor_2022`, `fernandez_digital_transformation_initi_2023`, `mukul_digital_transformation_in_ed_2023`, `aina_beyond_reforms_the_politics_2010`, `gunga_facing_the_challenges_of_e-l_2007`, `obanya_a_three-pronged_approach_to_1998`, `andriamparany_2008`, `ramangason_2024` | `becirovic_digital_pedagogy_the_use_of_2023`, `khaldi_gamification_2023` | Triangulation international / Afrique / Madagascar. |
| Chapitre 2 — Concepts et modèles | `mocquet_design_organisationnel_du_nu_2015`, `mocquet_la_gouvernance_universitaire_2014`, `tmte_digitalisation_in_higher_edu_2019`, `gkrimpizi_2022`, `fernandez_2023` | `nguyen_higher_education_policy_and_2023`, `idbenssi_2022` | Distinguer numérisation, digitalisation, transformation, maturité. |
| Chapitre 3 — Cadres théoriques | `ibarra-cisneros_2023`, `mocquet_2014`, `aina_2010`, `obanya_1998`, `ruhmland_challenging_transformation_2023` | `ayad_said_innovation_et_apprentissage_2024` | Articuler institutionnalisation, capital intellectuel, leadership, gouvernance. |
| Chapitre 4 — Hypothèses | `gkrimpizi_2022`, `fernandez_2023`, `mocquet_2014`, `tmte_2019` | `nurhas_2022`, `idbenssi_2022` | Justifier hypothèses sans alourdir. |
| Chapitre 5 — Épistémologie / Design | (Pas de nouvelles citations principales) | `ayad_said_2024` (méthode mixte ESR Mayotte) | Préserver la cohérence méthodologique. |
| Chapitre 6 — Terrain | `mesupres_2010-2011`, `mesupres_2018`, `mesupres_2022`, `auf_2014`, `mesupres-dtic_2011`, `pnud_2025`, `rakotovao_2024`, `andriamparany_2008`, `ramangason_2024` | `arrete-31122_2018`, `tdr-ami-35_2023`, `mamy_rapport_intermediaire_2014`, `alain_carayon_x_girod_projet_mades_2010`, `383719fre_2022` | Solidifier le cadrage institutionnel et chronologique. |
| Chapitre 7 — Matériels | (Sources institutionnelles uniquement) | `tdr-ami-35_2023` | Références techniques uniquement. |
| Chapitre 8 — Méthodes | (Pas de nouvelles citations centrales) | `mamaeva_2020` (cadre méthodologique DT) | Conserver les références méthodologiques classiques de la thèse. |
| Chapitre 9 — Compétences | `rafanomezantsoa_2024`, `tianarivelo_utilisation_des_tic_par_les_2023`, `mukul_2023`, `becirovic_2023` | `tdr-ami-35_2023`, `bouterraka_2025` | Confronter les résultats UMG à la littérature francophone. |
| Chapitre 10 — Pratiques numériques | `auf_2014`, `mesupres-dtic_2011`, `gkrimpizi_2022`, `mocquet_2015`, `ibarra-cisneros_2023`, `Quelle_gestion_des_ressources_educatives` | `idbenssi_2022`, `mushtaha_2022`, `wende_2020` | Appuyer le volet administratif (PGI Cocktail, ScolariX). |
| Chapitre 11 — Analyses | (Citations interprétatives seulement) | `gkrimpizi_2022`, `fernandez_2023` | Lire les écarts à travers maturité/barrières. |
| Chapitre 12 — Synthèse quali/quanti | `rafanomezantsoa_2024`, `Quelle_gestion_des_ressources_educatives`, `mocquet_2014`, `ibarra-cisneros_2023` | `ayad_said_2024`, `tianarivelo_2023` | Profils, bricolage, relais locaux. |
| Discussion (Partie 4) | `pnud_2025`, `mesupres_2022`, `auf_2014`, `gkrimpizi_2022`, `fernandez_2023`, `mocquet_2014`, `mocquet_2015`, `ibarra-cisneros_2023`, `ruhmland_2023`, `tmte_2019` | `nguyen_2023`, `idbenssi_2022`, `bouterraka_2025`, `mamaeva_2020` | Recommandations défendables. |
| Conclusion générale | `pnud_2025`, `mesupres_2022`, `mocquet_2014`, `gkrimpizi_2022`, `fernandez_2023`, `rafanomezantsoa_2024` | (Pas de P2 nécessaire) | Citer peu, mais pertinemment. |

## 10. Verdict global de l'audit

Le corpus récent est riche mais hétérogène. Une politique de citation économe est recommandée : viser au plus 60 entrées effectivement citées dans la thèse, dont une vingtaine portera la majorité de l'argumentation. Les chapitres empiriques (9 à 12) doivent rester gouvernés par les données primaires ; les nouvelles sources servent seulement de cadre interprétatif.

Les trois zones à plus forte valeur ajoutée bibliographique sont :

1. Le contexte malgache, désormais documenté de manière empirique (PNUD, MESUPRES, AUF/iRENALA, Laforgue, Rakotovao, Ramangason, Rafanomezantsoa, Andriamparany).
2. Le volet administratif universitaire, avec PGI Cocktail, ScolariX, ReNaSup, schémas directeurs, et les modèles de gouvernance numérique (Mocquet, Fernández, Gkrimpizi).
3. La discussion organisationnelle, avec barrières, maturité numérique, capital intellectuel, leadership et appropriation (Gkrimpizi, Fernández, Tømte, Ibarra-Cisneros, Ruhmland).

Risques identifiés à éviter :

- Surcitation des sources COVID-19 (à limiter à deux ou trois).
- Confusion entre sources institutionnelles malgaches et sources scientifiques (les premières doivent être citées avec @misc ou @techreport, pas @article).
- Maintien de fiches `machine-extracted` pour des entrées P1, ce qui fragilise la défense.

Suite recommandée : appliquer la Phase 3 (corrections BibTeX) sur les entrées listées en section 7, puis la Phase 4 (synthèse profonde) en mobilisant les seules entrées P1 + P2 dont les métadonnées sont stabilisées.
