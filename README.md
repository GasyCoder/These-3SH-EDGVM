# Thèse de Doctorat — EDGVM / 3SH (Université de Mahajanga)

## Gestion pédagogique et administrative face à la transformation numérique : cas de l'Université de Mahajanga

- **Auteur** : BEZARA Roussel Florent
- **École doctorale** : EDGVM (Génie du Vivant et Modélisation)
- **Équipe d'accueil** : EAD 7 — Sciences des Sociétés et Sciences de l'Homme (3SH)
- **Université** : Université de Mahajanga (UMG), Madagascar
- **Année** : 2026

---

## Présentation du dépôt

Ce dépôt rassemble les sources de la thèse au format Markdown, les scripts du pipeline de compilation et d'analyse, les métadonnées bibliographiques (Zotero/Pandoc) ainsi que les règles d'audit linguistique anti-IA. Il a vocation à rester reproductible et public. Les données brutes d'enquête, les exports DOCX/PDF générés et les PDF d'articles sous droit sont **exclus** du suivi Git et stockés localement dans `data_private/` ou hors du dépôt.

Voir `docs/DONNEES.md` pour la politique de confidentialité, `docs/PIPELINE.md` pour le workflow complet et `docs/COMMANDES.md` pour les commandes classées par usage.

---

## Structure réelle du projet

```
theses/
├── README.md
├── .gitignore
│
├── manuscript/                           # Sources Markdown de la thèse
│   ├── 00_abreviations.md                # Sigles et abréviations
│   ├── 00_introduction_generale.md       # Introduction générale
│   ├── 00_resume_abstract.md             # Résumé / abstract
│   ├── 01_chapitre1_etat_art.md          # Partie 1 — Cadre théorique
│   ├── 02_chapitre2_concepts_modeles.md
│   ├── 03_chapitre3_cadres_theoriques.md
│   ├── 04_chapitre4_hypotheses.md
│   ├── 05_chapitre5_epistemologie_design.md  # Partie 2 — Matériels et Méthodes
│   ├── 06_chapitre6_terrain.md
│   ├── 07_chapitre7_materiels.md
│   ├── 08_chapitre8_methodes.md
│   ├── 09_chapitre9_profil_descriptif.md # Partie 3 — Résultats
│   ├── 10_chapitre10_pratiques_numeriques.md
│   ├── 11_chapitre11_analyses_hypotheses.md
│   ├── 12_chapitre12_synthese_quali_quanti.md
│   ├── 13_partie4_discussion.md          # Partie 4 — Discussion
│   ├── 14_conclusion_generale.md         # Conclusion générale
│   ├── 15_annexe_glossaire.md            # Annexes / glossaire
│   └── these-complet.md                  # Document fusionné
│
├── bibliography/                         # Bibliographie et styles Pandoc
│   ├── references.bib                    # Bibliographie BibTeX (Zotero)
│   ├── apa.csl                           # Style de citation APA 7
│   └── reference-template.docx           # Template DOCX (généré)
│
├── docs/                                 # Documentation du projet
│   ├── PIPELINE.md                       # Workflow complet
│   ├── COMMANDES.md                      # Commandes classées par usage
│   ├── DONNEES.md                        # Politique éthique des données
│   └── codebook_variables.md             # Codebook variables enquête
│
├── scripts/                              # Pipeline Python + bash
├── data_collection/                      # Templates publics de saisie
├── references/                           # PDFs et métadonnées Zotero
├── .claude/rules_fr/                     # Règles d'audit anti-IA (YAML)
│
├── figures/                              # Figures publiques (PNG)
│   └── provisoire/                       # Figures de travail
├── fiches/                               # Fiches de lecture
├── diagrams/                             # Diagrammes Mermaid
├── prompts/                              # Prompts de travail
│
├── reports/                              # Rapports d'audit et d'analyse
│   ├── archive/                          # Versions historiques (anti_ai_*)
│   ├── audits/                           # Audits anti-IA par chapitre (courant)
│   ├── rewrites/                         # Reformulations proposées
│   ├── analyses/                         # Analyses, intégrations, plans
│   └── plagiat/                          # Audits plagiat datés
│
├── build/                                # NON versionné (sorties pipeline)
│   ├── filled/                           # Chapitres remplis (mock final)
│   ├── filled_provisoire/                # Chapitres remplis (mock provisoire)
│   └── synthese/                         # Synthèses DOCX/PDF compilées
│
└── data_private/                         # NON versionné (DOCX, PDF privés)
```

---

## Plan IMReD et état des chapitres

| Partie | Chapitres | Statut |
|:-------|:----------|:-------|
| **Introduction générale** | Contexte, problématique, objectifs, hypothèses | Rédigée |
| **Partie 1 — Cadre théorique** | Ch.1 État de l'art ; Ch.2 Concepts et modèles ; Ch.3 Cadres théoriques ; Ch.4 Hypothèses | Rédigée |
| **Partie 2 — Matériels et Méthodes** | Ch.5 Épistémologie et design ; Ch.6 Terrain ; Ch.7 Matériels ; Ch.8 Méthodes | Rédigée |
| **Partie 3 — Résultats** | Ch.9 Profil descriptif ; Ch.10 Pratiques numériques ; Ch.11 Analyses des hypothèses ; Ch.12 Synthèse quali-quanti | Créés, remplis via pipeline |
| **Partie 4 — Discussion** | Ch.13 Discussion intégrative | Créée |
| **Conclusion générale** | Ch.14 Conclusion | Créée |
| **Annexes / glossaire** | Ch.15 | Créés |

---

## Installation sur un nouveau poste

```bash
git clone git@github.com:GasyCoder/These-3SH-EDGVM.git theses
cd theses
make install           # installe deps Python, configure le hook Git, ajoute l'alias 'doctor'
source ~/.bashrc       # une fois, pour activer l'alias dans la session courante
doctor                 # diagnostic : tout doit être vert
```

Prérequis système : `python3` (≥ 3.9), `pip`, `pandoc`, `perl`, `git`. Sur Ubuntu :

```bash
sudo apt install python3 python3-pip pandoc perl git make
```

---

## Cibles Make disponibles

```bash
make help            # liste des cibles
make install         # setup complet (deps + hook + alias)
make doctor          # diagnostic de santé

# Compilation
make build           # tous les chapitres + these-complet en DOCX
make build-these     # uniquement these-complet
make build-provisoire # version provisoire (mock data + figures de travail)

# Audit anti-IA
make audit           # 17 chapitres (granulaire)
make audit-these     # document fusionné (global)

# Pipeline de données (fin d'enquête)
make analyse         # saisie_questionnaires.xlsx -> results.yaml
make fill            # remplir placeholders in-place (chap. 9-12 + these-complet.md)
make pipeline        # tout-en-un : analyse + fill + audit + build

make clean           # nettoie les sorties build/
```

---

## Pipeline de travail

1. Rédaction des chapitres en Markdown avec citations `[@cle]` (style Pandoc).
2. Saisie des questionnaires dans `data_collection/saisie_questionnaires.xlsx` (fichier privé).
3. Analyse automatique via `scripts/analyse_from_xlsx.py`.
4. Génération de `data_collection/results.yaml` (fichier privé).
5. Injection des résultats dans les chapitres 9 à 12 par `scripts/fill_placeholders.py`.
6. Compilation DOCX/PDF via `scripts/build_docx.sh`.
7. Audit du style académique anti-IA avec `scripts/audit_ai_fr.py`.
8. Relecture scientifique manuelle.

Détail complet du workflow dans `docs/PIPELINE.md`.

---

## Commandes principales

```bash
# Générer le fichier Excel de saisie
python3 scripts/build_saisie_xlsx.py

# Analyser la saisie et afficher les résultats
python3 scripts/analyse_from_xlsx.py --show

# Analyser et remplir les chapitres résultats
python3 scripts/analyse_from_xlsx.py --fill

# Vérifier les placeholders avant injection
python3 scripts/fill_placeholders.py data_collection/results.yaml --check

# Compiler tous les chapitres en DOCX
bash scripts/build_docx.sh all

# Auditer le style académique (anti-IA)
python3 scripts/audit_ai_fr.py --all --mode detect
```

Voir `docs/COMMANDES.md` pour la liste complète et classée.

---

## Outils

- **Rédaction** : Markdown + Pandoc 3.x + citeproc
- **Bibliographie** : Zotero → `bibliography/references.bib` (BibTeX) + `references/references.json` (CSL-JSON), style APA 7 (`bibliography/apa.csl`)
- **Analyse quantitative** : Python (pandas, statsmodels, openpyxl), SPSS, macro PROCESS (Hayes)
- **Analyse qualitative** : NVivo / MAXQDA (corpus dans `data_private/`)
- **Figures** : Python (matplotlib), Mermaid (diagrammes)
- **Audit anti-IA** : `scripts/audit_ai_fr.py` + règles dans `.claude/rules_fr/ai_isms_fr.yaml`

---

## Données privées et fichiers non versionnés

Pour des raisons éthiques, juridiques et de droit d'auteur, les éléments suivants ne sont **pas** suivis par Git et restent locaux :

- `data_private/` — DOCX sources, PDF de cadrage, questionnaires remplis, exports SPSS, verbatims
- `data_collection/saisie_questionnaires.xlsx` et `results*.yaml` — données individuelles d'enquête
- `references/recentes_ref/`, `references/new-sources-pdf/`, `references/references_with_files_bib/files/` — PDF d'articles et corpus Zotero (droits d'auteur tiers)
- `build/` — sorties intermédiaires du pipeline (chapitres remplis, synthèses compilées)
- `*.docx`, `*.pdf`, `*.xlsx` — exports générés par défaut

Détail des règles d'exclusion dans `.gitignore`. Politique éthique complète dans `docs/DONNEES.md`.

---

## Distinction fichiers publics / fichiers locaux

| Type | Suivi Git | Local seulement |
|:-----|:----------|:----------------|
| Chapitres `manuscript/*.md` | Oui | — |
| Scripts du pipeline | Oui | — |
| `bibliography/references.bib`, `references/references.json`, `bibliography/apa.csl` | Oui | — |
| Templates publics (`data_template.csv`, `results_template.yaml`, etc.) | Oui | — |
| Saisie de questionnaires `.xlsx` | Non | Oui |
| Résultats `.yaml` non templates | Non | Oui |
| DOCX/PDF compilés | Non | Oui |
| PDF d'articles tiers | Non | Oui |
| Verbatims, entretiens, données nominatives | Non | Oui (chiffré idéalement) |

---

## Documentation complémentaire

- `docs/PIPELINE.md` — workflow complet de la chaîne de compilation et d'analyse
- `docs/DONNEES.md` — politique éthique et de confidentialité des données
- `docs/COMMANDES.md` — commandes Git, Python, Pandoc et fusion classées par usage
- `docs/codebook_variables.md` — codebook des variables d'enquête
- `references/README.md` — gestion de la bibliographie (Zotero, BibTeX, droits d'auteur)
- `data_collection/GUIDE_REMPLISSAGE.md` — guide de saisie du questionnaire
