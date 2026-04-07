# Thèse de Doctorat - 3SH / EDGVM

## Gestion pédagogique et administrative face à la transformation numérique : Cas de l'Université de Mahajanga

**Auteur** : BEZARA Roussel Florent  
**École Doctorale** : Génie du Vivant et Modélisation (EDGVM)  
**Université** : Université de Mahajanga (UMG), Madagascar  
**Année** : 2026  

---

## Structure du projet

```
theses/
├── 00_introduction_generale.md       # Introduction générale
├── 01_chapitre1_etat_art.md          # Partie 1 : Cadre théorique
├── 02_chapitre2_concepts_modeles.md
├── 03_chapitre3_cadres_theoriques.md
├── 04_chapitre4_hypotheses.md
├── 05_chapitre5_epistemologie_design.md  # Partie 2 : Matériels et Méthodes
├── 06_chapitre6_terrain.md
├── 07_chapitre7_materiels.md
├── 08_chapitre8_methodes.md
├── these-complet.md                  # Document fusionné
├── references.bib                    # Bibliographie BibTeX (275 refs, Zotero)
├── apa.csl                           # Style de citation APA 7
├── figures/                          # Figures et graphiques (PNG)
├── fiches/                           # Fiches de lecture
├── references/                       # Index JSON des références
├── scripts/                          # Outils : audit IA, parsing Zotero, fiches
├── rules_fr/                         # Règles d'audit (YAML)
├── reports/                          # Rapports d'audit générés
└── data_private/                     # PDFs, docx sources (non versionné)
```

## Plan IMReD

| Partie | Chapitres | Statut |
|:-------|:----------|:-------|
| **Introduction générale** | Contexte, problématique, objectifs | Rédigé |
| **Partie 1 : Cadre théorique** | Ch.1 État de l'art, Ch.2 Concepts, Ch.3 Cadres théoriques, Ch.4 Hypothèses | Rédigé |
| **Partie 2 : Matériels et Méthodes** | Ch.5 Épistémologie, Ch.6 Terrain, Ch.7 Matériels, Ch.8 Méthodes | Rédigé |
| **Partie 3 : Résultats** | Ch.9-12 | En attente (collecte) |
| **Partie 4 : Discussion** | Ch.13-15 | En attente |
| **Conclusion générale** | | En attente |

## Compilation

```bash
pandoc these-complet.md \
  --from markdown --to docx --citeproc \
  --bibliography=references.bib --csl=apa.csl \
  --toc --toc-depth=3 --output=these-complet.docx
```

## Outils

- **Rédaction** : Markdown + Pandoc v3.x + citeproc
- **Bibliographie** : Zotero (export BibTeX), APA 7
- **Audit anti-IA** : `scripts/audit_ai_fr.py` + `rules_fr/ai_isms_fr.yaml`
- **Analyse quantitative** : SPSS v.26, macro PROCESS (Hayes)
- **Analyse qualitative** : NVivo / MAXQDA
- **Figures** : Python (matplotlib)
