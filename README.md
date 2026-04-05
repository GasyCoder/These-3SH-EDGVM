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
├── 00_introduction_generale.md
├── 01_chapitre1_etat_art.md
├── 02_chapitre2_concepts_modeles.md
├── 03_chapitre3_cadres_theoriques.md
├── 04_chapitre4_hypotheses.md
├── 05_chapitre5_epistemologie_design.md
├── 06_chapitre6_terrain_population.md
├── 07_chapitre7_procedures_analyse.md
├── these-complet.md          # Document fusionné
├── these-complet.docx        # Export Word (Pandoc)
├── references.bib            # Bibliographie BibTeX (Zotero)
├── apa.csl                   # Style de citation APA 7
├── figures/                  # Figures et graphiques
│   ├── fig_carte_madagascar.png
│   ├── fig_design_recherche.png
│   ├── fig_echantillon_instruments.png
│   └── fig_organigramme_umg.png
└── PLAN_THESE_IMReD.pdf      # Plan de thèse IMReD
```

## Plan IMReD

| Partie | Chapitres | Statut |
|:-------|:----------|:-------|
| **Introduction générale** | Contexte, problématique, objectifs | Terminé |
| **Partie 1 : Cadre théorique** | Ch.1 Etat de l'art, Ch.2 Concepts et modèles, Ch.3 Cadres théoriques, Ch.4 Hypothèses | Terminé |
| **Partie 2 : Matériels et Méthodes** | Ch.5 Epistémologie, Ch.6 Terrain et instruments, Ch.7 Procédures et analyse | Terminé |
| **Partie 3 : Résultats** | Ch.8-11 | En attente (collecte de données) |
| **Partie 4 : Discussion** | Ch.12-14 | En attente |
| **Conclusion générale** | | En attente |

## Compilation

```bash
pandoc these-complet.md \
  --from markdown \
  --to docx \
  --citeproc \
  --bibliography=references.bib \
  --csl=apa.csl \
  --toc --toc-depth=3 \
  --output=these-complet.docx
```

## Outils utilisés

- **Rédaction** : Markdown + Pandoc v3.x + citeproc
- **Bibliographie** : Zotero (export BibTeX), APA 7
- **Analyse quantitative** : SPSS v.26, macro PROCESS (Hayes)
- **Analyse qualitative** : NVivo / MAXQDA
- **Figures** : Python (matplotlib)
