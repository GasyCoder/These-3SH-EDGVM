* =============================================================================.
* SYNTAXE SPSS - ANALYSE COMPLETE - THESE BEZARA.
* Transformation numerique - Universite de Mahajanga.
* =============================================================================.
* Usage :
*   1. Importer data_template.csv dans SPSS (Fichier > Lire donnees texte).
*   2. Ouvrir ce fichier (Fichier > Ouvrir > Syntaxe).
*   3. Executer tout (Ctrl+A puis F5).
*   4. Exporter la sortie en PDF ou Excel.
*   5. Les resultats alimenteront results_template.yaml.
* =============================================================================.

* -----------------------------------------------------------------------------.
* 0. PREPARATION - ETIQUETTES ET VALEURS.
* -----------------------------------------------------------------------------.

VARIABLE LABELS
  ID 'Identifiant questionnaire'
  ETAB 'Type etablissement'
  A1 'Sexe'
  A2 'Tranche age'
  A3 'Categorie professionnelle'
  A4 'Etablissement de rattachement'
  A5 'Anciennete'
  A6 'Niveau etude'.

VALUE LABELS
  A1 1 'Masculin' 2 'Feminin'
  /A2 1 'Moins de 30 ans' 2 '30-39 ans' 3 '40-49 ans' 4 '50 ans et plus'
  /A3 1 'Enseignant-chercheur' 2 'Personnel administratif' 3 'Responsable pedagogique' 4 'Responsable TIC' 5 'Autre'
  /A5 1 'Moins de 5 ans' 2 '5-10 ans' 3 '11-20 ans' 4 'Plus de 20 ans'
  /A6 1 'Licence' 2 'Master' 3 'Doctorat' 4 'Professorat' 5 'Autre'.

* Likert 1-5 pour toutes les sections B-G, I.
VALUE LABELS B1 B2 B3 B4 B5 B6
             C1 C2 C3 C4 C5 C6 C7
             D1 D2 D3 D4 D5 D6
             E1 E2 E3 E4 E5
             F1 F2 F3 F4 F5
             G1 G2 G3 G4 G5 G6 G7 G8 G9 G10 G11 G12 G13
             I1 I2 I3 I4 I5
    1 'Pas du tout d accord'
    2 'Pas d accord'
    3 'Neutre'
    4 'D accord'
    5 'Tout a fait d accord'.

MISSING VALUES B1 TO I5 (9).

EXECUTE.

* -----------------------------------------------------------------------------.
* 1. CALCUL DES SCORES COMPOSITES.
* -----------------------------------------------------------------------------.

COMPUTE B_SCORE = MEAN(B1, B2, B3, B4, B5, B6).
COMPUTE C_SCORE = MEAN(C1, C2, C3, C4, C5, C6, C7).
COMPUTE D_SCORE = MEAN(D1, D2, D3, D4, D5, D6).
COMPUTE E_SCORE = MEAN(E1, E2, E3, E4, E5).
COMPUTE F_SCORE = MEAN(F1, F2, F3, F4, F5).

COMPUTE G_PE_SCORE = MEAN(G1, G2, G3).
COMPUTE G_EE_SCORE = MEAN(G4, G5).
COMPUTE G_SI_SCORE = MEAN(G6, G7).
COMPUTE G_FC_SCORE = MEAN(G8, G9, G10).
COMPUTE G_USE_SCORE = MEAN(G11, G12, G13).
COMPUTE G_SCORE = MEAN(G1 TO G13).

COMPUTE I_SCORE = MEAN(I1, I2, I3, I4, I5).

VARIABLE LABELS
  B_SCORE 'Score infrastructure'
  C_SCORE 'Score gestion pedagogique'
  D_SCORE 'Score gestion administrative'
  E_SCORE 'Score competences numeriques'
  F_SCORE 'Score facteurs organisationnels'
  G_SCORE 'Score global appropriation'
  G_USE_SCORE 'Score comportement d usage'
  I_SCORE 'Score gouvernance'.

EXECUTE.

* -----------------------------------------------------------------------------.
* 2. STATISTIQUES DESCRIPTIVES - SECTION A (Tableau 21).
* -----------------------------------------------------------------------------.

FREQUENCIES VARIABLES=A1 A2 A3 A5 A6
  /ORDER=ANALYSIS.

CROSSTABS
  /TABLES=A3 BY A4
  /CELLS=COUNT COLUMN
  /COUNT ROUND CELL.

* -----------------------------------------------------------------------------.
* 3. STATISTIQUES DESCRIPTIVES - ITEMS B, C, D, E, F, G, I (Tableaux 22-27).
* -----------------------------------------------------------------------------.

DESCRIPTIVES VARIABLES=B1 B2 B3 B4 B5 B6 B_SCORE
  /STATISTICS=MEAN STDDEV MIN MAX.

DESCRIPTIVES VARIABLES=C1 C2 C3 C4 C5 C6 C7 C_SCORE
  /STATISTICS=MEAN STDDEV MIN MAX.

DESCRIPTIVES VARIABLES=D1 D2 D3 D4 D5 D6 D_SCORE
  /STATISTICS=MEAN STDDEV MIN MAX.

DESCRIPTIVES VARIABLES=E1 E2 E3 E4 E5 E_SCORE
  /STATISTICS=MEAN STDDEV MIN MAX.

DESCRIPTIVES VARIABLES=F1 F2 F3 F4 F5 F_SCORE
  /STATISTICS=MEAN STDDEV MIN MAX.

DESCRIPTIVES VARIABLES=G_PE_SCORE G_EE_SCORE G_SI_SCORE G_FC_SCORE G_USE_SCORE G_SCORE
  /STATISTICS=MEAN STDDEV MIN MAX.

DESCRIPTIVES VARIABLES=I1 I2 I3 I4 I5 I_SCORE
  /STATISTICS=MEAN STDDEV MIN MAX.

* Pourcentages d accord (4 ou 5) pour chaque item.
FREQUENCIES VARIABLES=B1 B2 B3 B4 B5 B6
                      C1 C2 C3 C4 C5 C6 C7
                      D1 D2 D3 D4 D5 D6
                      E1 E2 E3 E4 E5
                      F1 F2 F3 F4 F5
                      G1 G2 G3 G4 G5 G6 G7 G8 G9 G10 G11 G12 G13
                      I1 I2 I3 I4 I5
  /ORDER=ANALYSIS.

* -----------------------------------------------------------------------------.
* 4. FIABILITE - ALPHA DE CRONBACH (Tableau 25).
* -----------------------------------------------------------------------------.

RELIABILITY /VARIABLES=B1 B2 B3 B4 B5 B6 /MODEL=ALPHA /SUMMARY=TOTAL.
RELIABILITY /VARIABLES=C1 C2 C3 C4 C5 C6 C7 /MODEL=ALPHA /SUMMARY=TOTAL.
RELIABILITY /VARIABLES=D1 D2 D3 D4 D5 D6 /MODEL=ALPHA /SUMMARY=TOTAL.
RELIABILITY /VARIABLES=E1 E2 E3 E4 E5 /MODEL=ALPHA /SUMMARY=TOTAL.
RELIABILITY /VARIABLES=F1 F2 F3 F4 F5 /MODEL=ALPHA /SUMMARY=TOTAL.
RELIABILITY /VARIABLES=G1 G2 G3 G4 G5 G6 G7 G8 G9 G10 G11 G12 G13 /MODEL=ALPHA /SUMMARY=TOTAL.
RELIABILITY /VARIABLES=I1 I2 I3 I4 I5 /MODEL=ALPHA /SUMMARY=TOTAL.

* -----------------------------------------------------------------------------.
* 5. ANOVA - SCORES PAR CATEGORIE D ACTEUR (Tableau 27).
* -----------------------------------------------------------------------------.

ONEWAY B_SCORE C_SCORE D_SCORE E_SCORE G_SCORE BY A3
  /STATISTICS DESCRIPTIVES HOMOGENEITY
  /POSTHOC=TUKEY ALPHA(0.05).

* -----------------------------------------------------------------------------.
* 6. SCORES PAR ETABLISSEMENT (Tableau 30).
* -----------------------------------------------------------------------------.

MEANS TABLES=B_SCORE C_SCORE D_SCORE G_SCORE BY A4
  /CELLS=MEAN STDDEV COUNT.

* -----------------------------------------------------------------------------.
* 7. COMPARAISON UMG VS COMPARATIVES (Tableau 31).
* -----------------------------------------------------------------------------.

T-TEST GROUPS=ETAB('UMG' 'COMP')
  /VARIABLES=B_SCORE C_SCORE D_SCORE.

* -----------------------------------------------------------------------------.
* 8. BESOINS PRIORITAIRES - RANGS MOYENS (Tableau 32).
* -----------------------------------------------------------------------------.

DESCRIPTIVES VARIABLES=H1 H2 H3 H4 H5 H6
  /STATISTICS=MEAN.

* -----------------------------------------------------------------------------.
* 9. TEST H1 - PAIRED T-TEST (C_SCORE vs D_SCORE) - Tableau 33.
* -----------------------------------------------------------------------------.

T-TEST PAIRS=C_SCORE WITH D_SCORE (PAIRED).

* Version non-parametrique si normalite violee :.
NPAR TESTS /WILCOXON=C_SCORE WITH D_SCORE (PAIRED).

* -----------------------------------------------------------------------------.
* 10. CORRELATIONS BIVARIEES (Tableau 34).
* -----------------------------------------------------------------------------.

CORRELATIONS VARIABLES=B_SCORE C_SCORE D_SCORE E_SCORE F_SCORE G_SCORE I_SCORE
  /PRINT=TWOTAIL NOSIG
  /MISSING=PAIRWISE.

* -----------------------------------------------------------------------------.
* 11. DIAGNOSTIC DES CONDITIONS DE REGRESSION (Tableau 35).
* -----------------------------------------------------------------------------.

* Normalite - Kolmogorov-Smirnov.
EXAMINE VARIABLES=C_SCORE D_SCORE
  /PLOT HISTOGRAM NPPLOT
  /STATISTICS DESCRIPTIVES.

* Multicollinearite et Durbin-Watson via REGRESSION.

* -----------------------------------------------------------------------------.
* 12. TEST H2 - REGRESSION HIERARCHIQUE SUR C_SCORE (Tableaux 36-37).
* -----------------------------------------------------------------------------.

REGRESSION
  /MISSING LISTWISE
  /STATISTICS COEFF OUTS R ANOVA CHANGE COLLIN TOL
  /CRITERIA=PIN(.05) POUT(.10)
  /NOORIGIN
  /DEPENDENT C_SCORE
  /METHOD=ENTER A1 A2 A5
  /METHOD=ENTER B_SCORE
  /METHOD=ENTER E_SCORE
  /METHOD=ENTER F_SCORE
  /RESIDUALS DURBIN.

* -----------------------------------------------------------------------------.
* 13. TEST H2 - REGRESSION HIERARCHIQUE SUR D_SCORE (Tableaux 38-39).
* -----------------------------------------------------------------------------.

REGRESSION
  /MISSING LISTWISE
  /STATISTICS COEFF OUTS R ANOVA CHANGE COLLIN TOL
  /CRITERIA=PIN(.05) POUT(.10)
  /NOORIGIN
  /DEPENDENT D_SCORE
  /METHOD=ENTER A1 A2 A5
  /METHOD=ENTER B_SCORE
  /METHOD=ENTER E_SCORE
  /METHOD=ENTER F_SCORE
  /RESIDUALS DURBIN.

* -----------------------------------------------------------------------------.
* 14. TEST H3 - MEDIATION PROCESS MODELE 4 (Tableaux 40-41).
* -----------------------------------------------------------------------------.
* NECESSITE la macro PROCESS de Hayes (www.processmacro.org).
* Charger PROCESS avant d executer :.
*   INCLUDE 'C:\process\process.sps'..
*.
* Puis executer :.

* Pour VD = C_SCORE, VI = F_SCORE, Mediateur = G_USE_SCORE.
PROCESS y=C_SCORE /x=F_SCORE /m=G_USE_SCORE /model=4 /boot=5000 /seed=1234.

* Pour VD = C_SCORE, VI = E_SCORE, Mediateur = G_USE_SCORE.
PROCESS y=C_SCORE /x=E_SCORE /m=G_USE_SCORE /model=4 /boot=5000 /seed=1234.

* Pour VD = D_SCORE, VI = F_SCORE, Mediateur = G_USE_SCORE.
PROCESS y=D_SCORE /x=F_SCORE /m=G_USE_SCORE /model=4 /boot=5000 /seed=1234.

* Pour VD = D_SCORE, VI = E_SCORE, Mediateur = G_USE_SCORE.
PROCESS y=D_SCORE /x=E_SCORE /m=G_USE_SCORE /model=4 /boot=5000 /seed=1234.

* -----------------------------------------------------------------------------.
* FIN DE LA SYNTAXE.
* Tous les resultats doivent maintenant etre reportes dans :.
*   data_collection/results_template.yaml.
* Puis executer :.
*   python3 scripts/fill_placeholders.py data_collection/results.yaml.
* -----------------------------------------------------------------------------.
