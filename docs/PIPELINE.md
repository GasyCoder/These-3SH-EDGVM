# Pipeline de travail — Thèse EDGVM / UMG

Ce document décrit la chaîne complète de production de la thèse, de la rédaction Markdown jusqu'à la compilation DOCX et l'audit linguistique. Le pipeline est conçu pour être reproductible et pour séparer strictement les **sources publiques** (versionnées dans Git) des **données privées** (locales uniquement).

---

## 1. Vue d'ensemble

```
[Rédaction Markdown]
        |
        v
[Saisie XLSX]  --->  [analyse_from_xlsx.py]  --->  [results.yaml]
                                                          |
                                                          v
[Chapitres 9-12 avec placeholders]  ---  [fill_placeholders.py]
                                                          |
                                                          v
                                              [Chapitres remplis -> build/filled/]
                                                          |
                                                          v
[bibliography/references.bib + apa.csl + reference-template.docx]
                                                          |
                                                          v
                                              [build_docx.sh -> Pandoc]
                                                          |
                                                          v
                                              [DOCX dans data_private/word_docs/]
                                                          |
                                                          v
                                              [audit_ai_fr.py -> rapport]
                                                          |
                                                          v
                                              [Relecture humaine]
```

---

## 2. Rôle des principaux fichiers et dossiers

### 2.1 Sources Markdown

Les fichiers `00_*.md` à `15_*.md` à la racine constituent les chapitres de la thèse. Chaque chapitre est écrit en prose continue, sans bullet points dans le corps du texte, avec des citations parenthétiques `[@cle]` ou narratives `[-@cle]` au format Pandoc.

Le fichier `manuscript/these-complet.md` est la concaténation fusionnée des chapitres, régénérée à la demande.

### 2.2 Bibliographie

- `bibliography/references.bib` — Bibliographie principale au format BibTeX, exportée depuis Zotero. C'est le fichier que Pandoc utilise via `--bibliography=bibliography/references.bib`.
- `references/references.json` — Même bibliographie au format CSL-JSON, utile pour les outils qui préfèrent ce format.
- `bibliography/apa.csl` — Feuille de style CSL pour le rendu APA 7.
- `bibliography/reference-template.docx` — Template Pandoc (non versionné, régénéré par `scripts/build_reference_template.py`).

Voir `references/README.md` pour la procédure d'ajout d'une référence.

### 2.3 Données de collecte (`data_collection/`)

**Templates publics versionnés** :

- `data_template.csv` — Structure CSV vide du questionnaire.
- `results_template.yaml` — Squelette du fichier de résultats.
- `variables_dictionary.csv` — Dictionnaire des variables d'enquête.
- `madagascar_boundary.geojson` — Limites géographiques de Madagascar.
- `analyse_spss.sps` — Syntaxe SPSS de référence.
- `GUIDE_REMPLISSAGE.md` — Guide de saisie pour les enquêteurs.

**Fichiers privés non versionnés** :

- `saisie_questionnaires.xlsx` — Saisie réelle des réponses individuelles.
- `results.yaml` — Résultats agrégés issus de l'analyse statistique.
- `results_full_mock.yaml` — Jeu de mock pour tests de pipeline.

### 2.4 Résultats agrégés (`results.yaml`)

Le fichier `data_collection/results.yaml` contient, sous forme structurée, les statistiques descriptives, les coefficients, les tableaux d'effectifs et les indicateurs qui seront injectés dans les chapitres 9 à 12 par `fill_placeholders.py`. Sa structure suit `results_template.yaml`.

### 2.5 Scripts Python (`scripts/`)

| Script | Rôle |
|:-------|:-----|
| `build_saisie_xlsx.py` | Génère le fichier Excel de saisie à partir des templates |
| `analyse_from_xlsx.py` | Analyse statistique depuis `saisie_questionnaires.xlsx` |
| `fill_placeholders.py` | Injecte `results.yaml` dans les chapitres 9-12 |
| `fill_mock_data.py` / `fill_mock_quali.py` | Remplit avec un jeu mock pour tests |
| `audit_ai_fr.py` | Audit anti-IA selon `.claude/rules_fr/ai_isms_fr.yaml` |
| `build_docx.sh` | Compilation Pandoc en DOCX |
| `build_reference_template.py` | Régénère le template Pandoc |
| `zotero_parse.py` | Parse l'export Zotero pour bâtir l'index |
| `generate_*.py` | Génèrent figures, cartes et schémas |
| `postprocess_docx.py` | Retouches sur DOCX compilé |
| `pagebreak.lua` | Filtre Lua Pandoc pour sauts de page |

### 2.6 Règles d'audit (`.claude/rules_fr/`)

- `.claude/rules_fr/ai_isms_fr.yaml` — Liste des tics d'IA, connecteurs surutilisés, métaphores clichées et tournures à éviter.
- `.claude/rules_fr/rules.yaml` — Règles complémentaires.

### 2.7 Sorties

- `build/filled/` (non versionné) — Chapitres 9-12 remplis avec les vraies valeurs.
- `build/filled_provisoire/` (non versionné) — Sorties intermédiaires avec mock.
- `data_private/word_docs/` (non versionné) — DOCX compilés par Pandoc.
- `reports/` — Rapports d'audit anti-IA et notes intermédiaires.

---

## 3. Rôle de Pandoc

Pandoc est l'outil central de compilation. Il transforme les `.md` en `.docx` en intégrant les citations via citeproc, le style APA via `bibliography/apa.csl`, la bibliographie via `bibliography/references.bib` et la mise en page via `bibliography/reference-template.docx`.

Commande minimale équivalente à ce que fait `build_docx.sh` pour un chapitre :

```bash
pandoc manuscript/09_chapitre9_profil_descriptif.md \
  --from markdown+smart+pipe_tables \
  --to docx \
  --citeproc \
  --bibliography=bibliography/references.bib \
  --csl=bibliography/apa.csl \
  --reference-doc=reference-template.docx \
  -V lang=fr \
  --output=data_private/word_docs/09_chapitre9_profil_descriptif.docx
```

Le script `build_docx.sh` enchaîne cette commande pour tous les chapitres et compile aussi `manuscript/these-complet.md`.

---

## 4. Rôle de Claude / Codex dans la relecture

Les outils d'assistance type Claude ou Codex sont utilisés pour des tâches **bornées** :

- Détection de tics d'IA non couverts par `.claude/rules_fr/ai_isms_fr.yaml`.
- Reformulation de paragraphes signalés par l'audit.
- Vérification de cohérence inter-chapitres.
- Aide à la rédaction des sections résultats à partir de `results.yaml`.

Ces outils ne produisent **jamais** de contenu scientifique sans relecture humaine. Le skill `.claude/skills/ma-theses/SKILL.md` encadre les règles de style imposées (huit règles absolues, format de sortie, tics à bannir).

---

## 5. Commandes principales

### 5.1 Préparation de la saisie

```bash
python3 scripts/build_saisie_xlsx.py
```

Génère ou met à jour `data_collection/saisie_questionnaires.xlsx` à partir des templates.

### 5.2 Analyse de la saisie

```bash
# Afficher les résultats sans toucher aux chapitres
python3 scripts/analyse_from_xlsx.py --show

# Analyser et remplir les chapitres résultats
python3 scripts/analyse_from_xlsx.py --fill
```

### 5.3 Vérification des placeholders

```bash
python3 scripts/fill_placeholders.py data_collection/results.yaml --check
```

Liste les placeholders `{{X}}` présents dans les chapitres et vérifie que `results.yaml` les couvre.

### 5.4 Compilation DOCX

```bash
# Tous les chapitres + manuscript/these-complet.md
bash scripts/build_docx.sh all

# these-complet uniquement
bash scripts/build_docx.sh these

# Chapitres seulement
bash scripts/build_docx.sh chapters
```

Les `.docx` sont écrits dans `data_private/word_docs/` (hors Git).

### 5.5 Audit du style académique

```bash
# Sur tous les chapitres, mode détection
python3 scripts/audit_ai_fr.py --all --mode detect

# Sur un chapitre précis
python3 scripts/audit_ai_fr.py --input 13_partie4_discussion.md --mode detect

# Mode réécriture suggéré (à relire manuellement)
python3 scripts/audit_ai_fr.py --all --mode rewrite
```

Les rapports sont déposés dans `reports/`.

---

## 6. Reproductibilité

Pour un nouveau poste de travail :

```bash
git clone https://github.com/GasyCoder/These-3SH-EDGVM.git
cd These-3SH-EDGVM
python3 -m venv .venv && source .venv/bin/activate
pip install pandas openpyxl statsmodels python-docx pyyaml matplotlib
# Pandoc 3.x doit etre installe au niveau systeme
```

Les fichiers privés (`data_private/`, `data_collection/saisie_questionnaires.xlsx`, `results.yaml`) doivent être restaurés depuis une sauvegarde locale ou un Drive privé, car ils ne sont jamais commités.
