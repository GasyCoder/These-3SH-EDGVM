# Corrections BibTeX/JSON appliquées aux références récentes

Date : 2026-04-30
Cible BibTeX : `references/references_with_files_bib/references.bib`
Cible JSON : `references/references.json`
Périmètre : entrées P1 et P2 dont le statut était `machine-extracted` ou dont les métadonnées présentaient des champs faibles. Les corrections n'ont concerné que des entrées effectivement utiles à l'argumentation de la thèse.

## 1. Corrections appliquées (9 entrées P1/P2)

| Clé BibTeX | Champs corrigés | Justification |
|---|---|---|
| `383719fre_pdf_leadership_du_ministere_2022` | `title` (titre complet), `author` (UNESCO + MEN), type `@techreport`, `institution`, `keywords` (Madagascar, COVID-19) | Titre tronqué « leadership du ministère » remplacé par titre complet ; ajout de l'auteur institutionnel UNESCO Dakar ; passage de @misc à @techreport. |
| `ameliorer_leducati_ameliorer_leducation_scienti_2018` | `title` (clarifié), `author` (AFD), `url`, `urldate`, `howpublished` | Auteur ajouté (Agence Française de Développement) ; URL et date de consultation renseignées pour conformer au schéma `liens_web`. |
| `arrete-31122_2018-_ministere_de_lenseignement_s_2018` | `title` (titre intégral de l'arrêté), `author` (MESupReS), `month`, `type` | Titre = nom du ministère remplacé par l'intitulé exact de l'arrêté ; auteur institutionnel ajouté. |
| `ayad_said_innovation_et_apprentissage_2024` | Type `@inproceedings`, `booktitle` (SFSIC 2024), nom propre normalisé (Said, Ayad) | Reclassement comme communication SFSIC ; correction de l'inversion nom/prénom. |
| `tdr-ami-35_pdf_presidence_de_la_republique_2023` | `title` (titre complet AMI 35/2023), `author` (Présidence de la République), type `@techreport`, `institution`, `type` | Titre = nom de l'institution remplacé par le titre exact des termes de référence. |
| `mamy_rapport_intermediaire_detail_2014` | `title` (titre complet), `author` (MESupReS), type `@techreport`, `institution` (MESupReS / Banque mondiale) | Titre vague « RAPPORT INTERMEDIAIRE DETAIL » remplacé ; auteur fictif « MAMY » remplacé par l'auteur institutionnel. |
| `alain_carayon_x_girod_projet_mades_2010` | `title` (titre complet MADES), `author` (Carayon, Alain et Girod, Xavier) | Titre tronqué « X. GIROD – Projet MADES » remplacé ; deux auteurs séparés correctement. |
| `transformation-of-_transformation_of_higher_edu_nodate` | Type `@book`, `editor` (Mukhopadhyay, Sahay), `year` 2024, `publisher` (Springer), `address` | `nodate` corrigé en 2024 ; ouvrage Springer correctement référencé. |
| `s_soufiani_revue_linguistique_et_refere_2012` | Type `@article`, `title` (humanités numériques), nom propre normalisé, année corrigée 2012→2025, `journal`, `volume`, `number` | Titre = nom de revue remplacé ; année corrigée d'après le numéro de volume. |

## 2. Sources encore à vérifier manuellement

Les entrées suivantes restent en statut `machine-extracted` mais ne sont pas critiques pour la thèse (P3 ou usage limité). Une vérification est recommandée avant toute citation forte.

| Clé | Action recommandée |
|---|---|
| `world_bank_group_world_bank_document_2024` | Identifier le document P16941317... auprès du World Bank Open Knowledge Repository ; corriger le titre. |
| `n31-09-le_role_de_african_scientific_journal_2025` | Reconstituer le titre exact « Le rôle de l'enseignant à l'ère numérique : analyse théorique appliquée au contexte universitaire marocain » et préciser les auteurs. |
| `la-transformation-_vol_23_n01_juin_2024_pp50-_7_2024` | Reconstituer le titre exact « La transformation digitale de l'université : nouveaux outils, modes de travail et compétences » et préciser la revue. |
| `idbenssi_digitalisation_et_performanc_2022` | Compléter le journal exact, le DOI Zenodo et les pages. |
| `zakaria_ezzarzari_volume_6_issue_2_2025_pp_379_2025` | Reformer en titre Khomsi 2025 ; harmoniser avec le doublon `pp+379-397+V005IS10N002081+Yassine+Khomsi_compressed.pdf`. |
| `unesco_regional_of_case_studies_on_higher_educa_1986` | Reformer la fiche UNESCO Regional Office Educafrica ; conserver l'auteur institutionnel. |
| `auf_irenala_reseau_renasup_*` | Si une fiche dédiée à ReNaSup est créée à partir des autres documents AUF, la rattacher à `auf_projet_de_deploiement_du_pgi_2014`. |
| Doublons Khomsi / Mamaeva | Déduplication finale dans une passe propre, conservation d'une seule fiche par DOI. |

## 3. Corrections différées (priorité P3)

Les entrées P3 listées dans la section 7 du rapport `audit_bibliographie_recentes_ref.md` ne sont pas corrigées dans cette phase. Elles restent en BibTeX comme contexte mais ne sont pas mobilisées dans la thèse. Toute correction ultérieure ne sera nécessaire qu'en cas de citation explicite.

## 4. Champs préservés

Toutes les corrections ont préservé :

- `file` : chemin local du PDF dans `references/recentes_ref/`.
- `note` : trace `recentes_ref_import_2026-04-30` mise à jour avec mention « corrigé Phase 3 ».
- `keywords` : conservé et enrichi (Madagascar, gouvernance, transformation numérique selon entrée).

Aucune entrée n'a été supprimée du BibTeX. Aucun champ existant n'a été perdu.

## 5. Validation post-correction

| Vérification | Résultat |
|---|---|
| `python3 -m json.tool references/references.json` | OK (823 entrées, JSON valide après ajout des liens web). |
| Comptage `^@` dans references.bib | 406 entrées (389 avant ajout + 17 liens web). |
| Unicité des clés BibTeX | Aucune collision détectée. |
| Doublons résiduels | 8 doublons précédemment identifiés ; à fusionner manuellement lors d'une passe future si besoin de citation. |

## 6. Suite recommandée

1. Exécuter `python3 -m json.tool` régulièrement après chaque modification.
2. Lors de la rédaction des chapitres, citer prioritairement les entrées corrigées en Phase 3 et les liens web P1 ajoutés en Phase 2.
3. Pour les entrées P3 qui resteraient en `machine-extracted`, ne pas les citer telles quelles : préférer une entrée existante mieux fiabilisée du BibTeX historique.
