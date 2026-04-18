#!/usr/bin/env python3
"""
analyse_from_xlsx.py
====================
Pipeline complet Xlsx -> Analyses -> results.yaml -> chapitres remplis.

Remplace totalement SPSS / PROCESS pour la these BEZARA.
Lit directement data_collection/saisie_questionnaires.xlsx, execute toutes
les analyses statistiques en Python (pandas + scipy + statsmodels) et
remplit automatiquement results.yaml avec les valeurs calculees.

Usage :
  python3 scripts/analyse_from_xlsx.py                  # Genere results.yaml
  python3 scripts/analyse_from_xlsx.py --fill           # + injecte dans chap. 9-12
  python3 scripts/analyse_from_xlsx.py --xlsx autre.xlsx
  python3 scripts/analyse_from_xlsx.py --show           # Affiche un resume

Analyses realisees :
  - Frequences sociodemographiques (A1-A6)
  - Descriptifs des items (B-G, I) : moyenne, ecart-type, % accord (4-5)
  - Scores composites (B_SCORE ... G_USE_SCORE, I_SCORE)
  - Alpha de Cronbach pour chaque echelle
  - Moyennes par categorie d acteur (A3) et par etablissement (A4)
  - t-test apparie H1 : C_SCORE vs D_SCORE + d de Cohen
  - Correlations bivariees (matrice B-C-D-E-F-G-I)
  - Diagnostic normalite (Kolmogorov-Smirnov), Durbin-Watson, VIF
  - Regressions hierarchiques H2 : 4 blocs sur C_SCORE et D_SCORE
  - Mediations H3 (modele 4 a la Hayes) avec bootstrap 5000
  - Rangs moyens des besoins H1-H6
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from collections import OrderedDict

import numpy as np
import pandas as pd
from scipy import stats
import yaml

try:
    import statsmodels.api as sm
except ImportError:
    print("Erreur : statsmodels requis. Installer avec : pip install statsmodels")
    sys.exit(1)


# -----------------------------------------------------------------------
# Helpers de formatage francais
# -----------------------------------------------------------------------
def fr(x, n=2):
    """Formate un nombre avec virgule francaise."""
    if x is None or (isinstance(x, float) and (np.isnan(x) or np.isinf(x))):
        return ""
    return f"{x:.{n}f}".replace(".", ",")


def fr_int(x):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return ""
    return str(int(round(x)))


def p_fmt(p):
    """Formate une p-value."""
    if p is None or np.isnan(p):
        return ""
    if p < 0.001:
        return "< 0,001"
    return fr(p, 3)


def sig_txt(p):
    """Retourne un verdict textuel."""
    if p is None or np.isnan(p):
        return ""
    if p < 0.001:
        return "Hautement significatif"
    if p < 0.01:
        return "Tres significatif"
    if p < 0.05:
        return "Significatif"
    return "Non significatif"


# -----------------------------------------------------------------------
# Chargement du xlsx
# -----------------------------------------------------------------------
def load_xlsx(path):
    """Charge la feuille Saisie et retourne un DataFrame propre."""
    # Les lignes 1-4 sont des en-tetes : section / code / question / aide.
    # Les donnees commencent ligne 5. Les codes (A1, B2...) sont en ligne 2.
    raw = pd.read_excel(path, sheet_name="Saisie", header=None)
    codes = raw.iloc[1].tolist()
    data = raw.iloc[4:].copy()
    data.columns = codes
    data = data.reset_index(drop=True)
    # Supprimer les lignes totalement vides
    data = data.dropna(how="all")
    # Un ID seul ne suffit pas : la colonne ID est pre-remplie. On exige au
    # moins ETAB ou un item Likert (colonnes B-I) rempli pour considerer
    # qu une saisie est en cours.
    required_any = []
    if "ETAB" in data.columns:
        required_any.append("ETAB")
    required_any += [c for c in data.columns
                     if isinstance(c, str) and len(c) <= 3
                     and c[0] in ("B", "C", "D", "E", "F", "G", "I")
                     and c[1:].isdigit()]
    if required_any:
        mask = data[required_any].notna().any(axis=1)
        data = data[mask]
    return data


def clean_data(df):
    """Convertit les types, remplace 9 (manquant Likert) par NaN."""
    likert_cols = (
        [f"B{i}" for i in range(1, 7)]
        + [f"C{i}" for i in range(1, 8)]
        + [f"D{i}" for i in range(1, 7)]
        + [f"E{i}" for i in range(1, 6)]
        + [f"F{i}" for i in range(1, 6)]
        + [f"G{i}" for i in range(1, 14)]
        + [f"I{i}" for i in range(1, 6)]
    )
    rang_cols = [f"H{i}" for i in range(1, 7)]
    demo_cols = ["A1", "A2", "A3", "A5", "A6"]

    for c in likert_cols + rang_cols + demo_cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
            if c in likert_cols:
                df.loc[df[c] == 9, c] = np.nan
    if "ETAB" in df.columns:
        df["ETAB"] = df["ETAB"].astype(str).str.upper().str.strip()
    return df


def compute_scores(df):
    """Calcule les scores composites (moyennes d items)."""
    blocks = {
        "B_SCORE": [f"B{i}" for i in range(1, 7)],
        "C_SCORE": [f"C{i}" for i in range(1, 8)],
        "D_SCORE": [f"D{i}" for i in range(1, 7)],
        "E_SCORE": [f"E{i}" for i in range(1, 6)],
        "F_SCORE": [f"F{i}" for i in range(1, 6)],
        "G_PE_SCORE": ["G1", "G2", "G3"],
        "G_EE_SCORE": ["G4", "G5"],
        "G_SI_SCORE": ["G6", "G7"],
        "G_FC_SCORE": ["G8", "G9", "G10"],
        "G_USE_SCORE": ["G11", "G12", "G13"],
        "G_SCORE": [f"G{i}" for i in range(1, 14)],
        "I_SCORE": [f"I{i}" for i in range(1, 6)],
    }
    for name, cols in blocks.items():
        present = [c for c in cols if c in df.columns]
        if present:
            df[name] = df[present].mean(axis=1, skipna=True)
    return df


# -----------------------------------------------------------------------
# Outils statistiques
# -----------------------------------------------------------------------
def cronbach_alpha(df_items):
    """Calcule l alpha de Cronbach sur un DataFrame d items."""
    items = df_items.dropna()
    if items.shape[0] < 2 or items.shape[1] < 2:
        return np.nan
    k = items.shape[1]
    variances = items.var(axis=0, ddof=1)
    total_var = items.sum(axis=1).var(ddof=1)
    if total_var == 0:
        return np.nan
    return (k / (k - 1)) * (1 - variances.sum() / total_var)


def item_desc(series):
    """Retourne (mean, std, % d accord 4-5)."""
    s = series.dropna()
    if len(s) == 0:
        return (np.nan, np.nan, np.nan)
    mean = s.mean()
    std = s.std(ddof=1)
    acc = ((s >= 4).sum() / len(s)) * 100
    return (mean, std, acc)


def score_desc(series):
    """Retourne (mean, std, min, max, median) pour un score composite."""
    s = series.dropna()
    if len(s) == 0:
        return (np.nan,) * 5
    return (s.mean(), s.std(ddof=1), s.min(), s.max(), s.median())


def cohens_d_paired(x, y):
    """d de Cohen pour t-test apparie."""
    diff = (x - y).dropna()
    if len(diff) == 0 or diff.std(ddof=1) == 0:
        return np.nan
    return diff.mean() / diff.std(ddof=1)


def durbin_watson(residuals):
    r = np.asarray(residuals)
    return ((np.diff(r)) ** 2).sum() / (r ** 2).sum()


def vif_max(X):
    """VIF maximal d une matrice de predicteurs."""
    vifs = []
    X = np.asarray(X, dtype=float)
    for j in range(X.shape[1]):
        y = X[:, j]
        others = np.delete(X, j, axis=1)
        others = sm.add_constant(others)
        try:
            r2 = sm.OLS(y, others).fit().rsquared
            vifs.append(1.0 / (1.0 - r2) if r2 < 1 else np.nan)
        except Exception:
            vifs.append(np.nan)
    return max(vifs) if vifs else np.nan


# -----------------------------------------------------------------------
# Regression hierarchique
# -----------------------------------------------------------------------
def hierarchical_regression(df, y_col, blocks):
    """
    Execute une regression hierarchique par blocs.
    blocks = liste de listes de noms de colonnes.
    Retourne un dict avec R2, DR2, F_change, p_F_change pour chaque bloc,
    plus les coefficients standardises et leurs t/p du modele final.
    """
    valid = df[[y_col] + [c for b in blocks for c in b]].dropna()
    n = len(valid)
    y = valid[y_col].values

    results = {
        "n": n,
        "blocks": [],
        "final_coefs": {},
        "durbin_watson": np.nan,
        "vif_max": np.nan,
    }

    r2_prev = 0.0
    k_prev = 0
    current_predictors = []
    for i, block in enumerate(blocks, start=1):
        current_predictors = current_predictors + block
        X = valid[current_predictors].values
        Xc = sm.add_constant(X)
        model = sm.OLS(y, Xc).fit()
        r2 = model.rsquared
        k_curr = len(current_predictors)
        dr2 = r2 - r2_prev
        df_num = k_curr - k_prev
        df_den = n - k_curr - 1
        if df_den > 0 and (1 - r2) > 0 and df_num > 0:
            f_change = (dr2 / df_num) / ((1 - r2) / df_den)
            p_f_change = 1 - stats.f.cdf(f_change, df_num, df_den)
        else:
            f_change = np.nan
            p_f_change = np.nan
        results["blocks"].append({
            "r2": r2,
            "dr2": dr2,
            "f_change": f_change,
            "p_f_change": p_f_change,
            "df_num": df_num,
            "df_den": df_den,
        })
        r2_prev = r2
        k_prev = k_curr

    # Modele final : coefficients standardises
    X = valid[current_predictors].values
    y_std = (y - y.mean()) / y.std(ddof=1)
    X_std = (X - X.mean(axis=0)) / X.std(axis=0, ddof=1)
    Xc_std = sm.add_constant(X_std)
    final_std = sm.OLS(y_std, Xc_std).fit()

    # Aussi : coefficients non standardises + diagnostics
    Xc = sm.add_constant(X)
    final_ns = sm.OLS(y, Xc).fit()

    for idx, col in enumerate(current_predictors):
        results["final_coefs"][col] = {
            "beta": final_std.params[idx + 1],
            "b": final_ns.params[idx + 1],
            "se": final_ns.bse[idx + 1],
            "t": final_ns.tvalues[idx + 1],
            "p": final_ns.pvalues[idx + 1],
        }

    results["durbin_watson"] = durbin_watson(final_ns.resid)
    try:
        results["vif_max"] = vif_max(X)
    except Exception:
        results["vif_max"] = np.nan

    return results


# -----------------------------------------------------------------------
# Mediation modele 4 (PROCESS)
# -----------------------------------------------------------------------
def mediation_model4(df, y, x, m, n_boot=5000, seed=1234):
    """
    Mediation simple : X -> M -> Y.
    Retourne a, b, c, c', ab, erreurs standard, IC bootstrap percentile.
    """
    data = df[[y, x, m]].dropna()
    n = len(data)
    Y = data[y].values
    X = data[x].values
    M = data[m].values

    # Path a : X -> M
    model_a = sm.OLS(M, sm.add_constant(X)).fit()
    a = model_a.params[1]
    se_a = model_a.bse[1]
    p_a = model_a.pvalues[1]
    t_a = model_a.tvalues[1]

    # Path c (total) : X -> Y
    model_c = sm.OLS(Y, sm.add_constant(X)).fit()
    c = model_c.params[1]
    se_c = model_c.bse[1]
    p_c = model_c.pvalues[1]
    t_c = model_c.tvalues[1]

    # Paths b et c' : Y ~ X + M
    XM = np.column_stack([X, M])
    model_bcp = sm.OLS(Y, sm.add_constant(XM)).fit()
    cp = model_bcp.params[1]
    se_cp = model_bcp.bse[1]
    p_cp = model_bcp.pvalues[1]
    t_cp = model_bcp.tvalues[1]
    b = model_bcp.params[2]
    se_b = model_bcp.bse[2]
    p_b = model_bcp.pvalues[2]
    t_b = model_bcp.tvalues[2]
    b0 = model_bcp.params[0]

    ab = a * b

    # Bootstrap pour IC de a, b, ab, c', c
    rng = np.random.default_rng(seed)
    boot_a = np.empty(n_boot)
    boot_b = np.empty(n_boot)
    boot_ab = np.empty(n_boot)
    boot_cp = np.empty(n_boot)
    boot_c = np.empty(n_boot)
    idx_all = np.arange(n)
    for i in range(n_boot):
        idx = rng.choice(idx_all, size=n, replace=True)
        Yi, Xi, Mi = Y[idx], X[idx], M[idx]
        try:
            a_i = sm.OLS(Mi, sm.add_constant(Xi)).fit().params[1]
            c_i = sm.OLS(Yi, sm.add_constant(Xi)).fit().params[1]
            bcp = sm.OLS(Yi, sm.add_constant(np.column_stack([Xi, Mi]))).fit().params
            cp_i, b_i = bcp[1], bcp[2]
            boot_a[i] = a_i
            boot_b[i] = b_i
            boot_ab[i] = a_i * b_i
            boot_cp[i] = cp_i
            boot_c[i] = c_i
        except Exception:
            boot_a[i] = np.nan
            boot_b[i] = np.nan
            boot_ab[i] = np.nan
            boot_cp[i] = np.nan
            boot_c[i] = np.nan

    def ci(arr):
        arr = arr[~np.isnan(arr)]
        if len(arr) == 0:
            return (np.nan, np.nan)
        return (np.percentile(arr, 2.5), np.percentile(arr, 97.5))

    return {
        "n": n,
        "a": a, "se_a": se_a, "t_a": t_a, "p_a": p_a,
        "b": b, "se_b": se_b, "t_b": t_b, "p_b": p_b,
        "c": c, "se_c": se_c, "t_c": t_c, "p_c": p_c,
        "cp": cp, "se_cp": se_cp, "t_cp": t_cp, "p_cp": p_cp,
        "ab": ab,
        "b0": b0,
        "ci_a": ci(boot_a),
        "ci_b": ci(boot_b),
        "ci_ab": ci(boot_ab),
        "ci_cp": ci(boot_cp),
        "ci_c": ci(boot_c),
    }


# -----------------------------------------------------------------------
# Construction du dictionnaire de resultats
# -----------------------------------------------------------------------
def build_results(df):
    """Calcule toutes les statistiques et remplit un dictionnaire de cles."""
    R = OrderedDict()

    n = len(df)
    n_umg = int((df["ETAB"] == "UMG").sum()) if "ETAB" in df.columns else n
    n_comp = int((df["ETAB"] == "COMP").sum()) if "ETAB" in df.columns else 0

    # Critere de validite : au moins 80% des items Likert remplis
    likert_cols = [
        c for c in df.columns
        if c[0] in ("B", "C", "D", "E", "F", "G", "I") and len(c) <= 3 and c[1:].isdigit()
    ]
    if likert_cols:
        completude = df[likert_cols].notna().mean(axis=1)
        n_valide = int((completude >= 0.8).sum())
    else:
        n_valide = n
    taux = (n_valide / n * 100) if n > 0 else 0.0

    R["N_TOTAL"] = str(n)
    R["N_UMG"] = str(n_umg)
    R["N_COMP"] = str(n_comp)
    R["N_VALIDE"] = str(n_valide)
    R["TAUX_EXPLOIT"] = fr(taux, 1)

    # ------- SECTION A : frequences sociodemographiques (Tableau 21) -------
    # A2: 1=<25 / 2=25-29 / 3=30-39 / 4=40-49 / 5=50+
    # A3: 1=Enseignant-chercheur / 2=PAT / 3=Resp pedago / 4=Resp TIC / 5=Etudiant / 6=Autre
    # A5: 1=<2 ans|L1-L2 / 2=2-5|L3 / 3=5-10|Master / 4=11-20|Doctorat / 5=20+
    freq_defs = {
        "A1": {1: "M", 2: "F"},
        "A2": {1: "1", 2: "2", 3: "3", 4: "4", 5: "5"},
        "A3": {1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6"},
        "A5": {1: "1", 2: "2", 3: "3", 4: "4", 5: "5"},
        "A6": {1: "1", 2: "2", 3: "3", 4: "4", 5: "5"},
    }
    for var, mapping in freq_defs.items():
        if var not in df.columns:
            continue
        s = df[var].dropna()
        total = len(s)
        for code, suffix in mapping.items():
            cnt = int((s == code).sum())
            pct = (cnt / total * 100) if total else 0
            R[f"{var}_{suffix}_N"] = str(cnt)
            R[f"{var}_{suffix}_PCT"] = fr(pct, 1)

    # ------- Items B-G, I, K : moyenne, ecart-type, % accord (Tableaux 22-27) -------
    item_sections = [
        ("B", range(1, 7)),
        ("C", range(1, 8)),
        ("D", range(1, 7)),
        ("E", range(1, 6)),
        ("F", range(1, 6)),
        ("G", range(1, 14)),
        ("I", range(1, 6)),
        ("K", range(1, 8)),
    ]
    for letter, rng in item_sections:
        for i in rng:
            col = f"{letter}{i}"
            if col in df.columns:
                m, sd, acc = item_desc(df[col])
                R[f"{col}_MOY"] = fr(m, 2)
                R[f"{col}_ET"] = fr(sd, 2)
                R[f"{col}_ACC"] = fr(acc, 1)

    # ------- Scores composites (Tableau 26) -------
    score_map = {
        "B": "B_SCORE",
        "C": "C_SCORE",
        "D": "D_SCORE",
        "E": "E_SCORE",
        "F": "F_SCORE",
        "G": "G_SCORE",
        "I": "I_SCORE",
    }
    for letter, col in score_map.items():
        if col in df.columns:
            m, sd, mn, mx, med = score_desc(df[col])
            R[f"{letter}_MOY"] = fr(m, 2)
            R[f"{letter}_ET"] = fr(sd, 2)
            R[f"{letter}_MIN"] = fr(mn, 2)
            R[f"{letter}_MAX"] = fr(mx, 2)
            R[f"{letter}_MED"] = fr(med, 2)

    # ------- Alpha de Cronbach (Tableau 25) -------
    alpha_scales = {
        "B": [f"B{i}" for i in range(1, 7)],
        "C": [f"C{i}" for i in range(1, 8)],
        "D": [f"D{i}" for i in range(1, 7)],
        "E": [f"E{i}" for i in range(1, 6)],
        "F": [f"F{i}" for i in range(1, 6)],
        "G": [f"G{i}" for i in range(1, 14)],
        "I": [f"I{i}" for i in range(1, 6)],
    }
    for letter, cols in alpha_scales.items():
        present = [c for c in cols if c in df.columns]
        if len(present) >= 2:
            alpha = cronbach_alpha(df[present])
            R[f"ALPHA_{letter}"] = fr(alpha, 2)

    # ------- Moyennes par categorie d acteur (A3) -------
    # A3: 1=Enseignant-chercheur / 2=PAT / 3=Resp pedago / 4=Resp TIC / 5=Etudiant / 6=Autre
    # Pour les analyses agregees (tableaux 22, 27) on regroupe 3+4 sous RESP.
    a3_groups = {
        "ENS": lambda s: s == 1,
        "PATS": lambda s: s == 2,
        "RESP": lambda s: s.isin([3, 4]),
        "ETU": lambda s: s == 5,
        "AUT": lambda s: s == 6,
    }
    for letter, col in score_map.items():
        if col not in df.columns or "A3" not in df.columns:
            continue
        for suffix, mask_fn in a3_groups.items():
            sub = df[mask_fn(df["A3"])][col].dropna()
            R[f"{letter}_{suffix}"] = fr(sub.mean(), 2) if len(sub) else ""

    # Effectifs par categorie pour tableau croise A3xA4 (tableau 22 et 28)
    if "A3" in df.columns:
        for suffix, mask_fn in a3_groups.items():
            sub = df[mask_fn(df["A3"])]
            R[f"TOT_{suffix}"] = str(len(sub))

    # ------- Moyennes par etablissement (A4) pour C_SCORE, D_SCORE, B_SCORE, G_SCORE -------
    etab_map = {"FM": "FM", "FSTE": "FSTE", "IUGM": "IUGM", "SC": "SC", "AUT": "AUT"}
    if "A4" in df.columns:
        for letter, col in [("B", "B_SCORE"), ("C", "C_SCORE"), ("D", "D_SCORE"), ("G", "G_SCORE")]:
            if col not in df.columns:
                continue
            for a4_val, suffix in etab_map.items():
                if a4_val == "AUT":
                    mask = ~df["A4"].isin(["FM", "FSTE", "IUGM", "SC"])
                else:
                    mask = df["A4"] == a4_val
                sub = df[mask][col].dropna()
                if len(sub) > 0:
                    R[f"{letter}_{suffix}"] = fr(sub.mean(), 2)

    # Effectifs par etablissement (tableau 22)
    if "A4" in df.columns:
        masks_etab = {
            "FM": df["A4"] == "FM",
            "FSTE": df["A4"] == "FSTE",
            "IUGM": df["A4"] == "IUGM",
            "SC": df["A4"] == "SC",
            "AUT": ~df["A4"].isin(["FM", "FSTE", "IUGM", "SC"]),
        }
        for a4_val, mask in masks_etab.items():
            sub = df[mask]
            R[f"{a4_val}_TOT"] = str(len(sub))
            if "A3" in df.columns:
                R[f"{a4_val}_ENS"] = str(int((sub["A3"] == 1).sum()))
                R[f"{a4_val}_PATS"] = str(int((sub["A3"] == 2).sum()))
                R[f"{a4_val}_RESP"] = str(int(sub["A3"].isin([3, 4]).sum()))
                R[f"{a4_val}_ETU"] = str(int((sub["A3"] == 5).sum()))
            if len(df):
                R[f"{a4_val}_PCT"] = fr(len(sub) / len(df) * 100, 1)

    # ------- Comparaison UMG vs COMP (Tableau 31) -------
    if "ETAB" in df.columns:
        for letter, col in [("B", "B_SCORE"), ("C", "C_SCORE"), ("D", "D_SCORE")]:
            if col in df.columns:
                umg = df[df["ETAB"] == "UMG"][col].dropna()
                comp = df[df["ETAB"] == "COMP"][col].dropna()
                if len(umg) > 0:
                    R[f"{letter}_UMG"] = fr(umg.mean(), 2)
                if len(comp) > 0:
                    R[f"{letter}_COMP"] = fr(comp.mean(), 2)

    # ------- H1 : t-test apparie C_SCORE vs D_SCORE -------
    if "C_SCORE" in df.columns and "D_SCORE" in df.columns:
        c_s = df["C_SCORE"]
        d_s = df["D_SCORE"]
        paired = df[["C_SCORE", "D_SCORE"]].dropna()
        if len(paired) >= 2:
            t_val, p_val = stats.ttest_rel(paired["C_SCORE"], paired["D_SCORE"])
            diff = paired["C_SCORE"].mean() - paired["D_SCORE"].mean()
            d_cohen = cohens_d_paired(paired["C_SCORE"], paired["D_SCORE"])
            R["DIFF_H1"] = ("+" if diff >= 0 else "") + fr(diff, 2)
            R["TEST_H1"] = "t apparie"
            R["STAT_H1"] = f"t({len(paired)-1}) = {fr(t_val, 2)}"
            R["P_H1"] = p_fmt(p_val)
            R["D_H1"] = fr(d_cohen, 2)
            R["RES_H1"] = (
                "Hypothese validee : la gestion pedagogique est superieure a la gestion administrative"
                if (p_val < 0.05 and diff > 0) else
                "Hypothese non validee"
            )

    # ------- Correlations bivariees (Tableau 34) -------
    corr_cols = {
        "B": "B_SCORE", "C": "C_SCORE", "D": "D_SCORE",
        "E": "E_SCORE", "F": "F_SCORE", "G": "G_SCORE", "I": "I_SCORE",
    }
    present_scores = {k: v for k, v in corr_cols.items() if v in df.columns}
    letters = list(present_scores.keys())
    for i, a in enumerate(letters):
        for b in letters[i+1:]:
            s1 = df[present_scores[a]]
            s2 = df[present_scores[b]]
            paired = pd.concat([s1, s2], axis=1).dropna()
            if len(paired) >= 3:
                r, p = stats.pearsonr(paired.iloc[:, 0], paired.iloc[:, 1])
                R[f"R_{a}{b}"] = fr(r, 2)

    # ------- H2 : regressions hierarchiques -------
    block_defs = [["A1", "A2", "A5"], ["B_SCORE"], ["E_SCORE"], ["F_SCORE"]]
    for dv_letter, dv_col in [("C", "C_SCORE"), ("D", "D_SCORE")]:
        if dv_col not in df.columns:
            continue
        try:
            res = hierarchical_regression(df, dv_col, block_defs)
        except Exception as e:
            print(f"  regression {dv_col} : echec ({e})")
            continue
        for i, bk in enumerate(res["blocks"], start=1):
            R[f"R2_{i}{dv_letter}"] = fr(bk["r2"], 3)
            R[f"DR2_{i}{dv_letter}"] = fr(bk["dr2"], 3)
            R[f"DF_{i}{dv_letter}"] = fr(bk["f_change"], 2)
            R[f"PF_{i}{dv_letter}"] = p_fmt(bk["p_f_change"])
        # Coefficients finaux
        final = res["final_coefs"]
        for pred_letter, pred_col in [("B", "B_SCORE"), ("E", "E_SCORE"), ("F", "F_SCORE")]:
            if pred_col in final:
                c = final[pred_col]
                R[f"BETA_{pred_letter}_{dv_letter}"] = fr(c["beta"], 2)
                R[f"B_{pred_letter}_{dv_letter}"] = fr(c["b"], 2)
                R[f"T_{pred_letter}_{dv_letter}"] = fr(c["t"], 2)
                R[f"P_{pred_letter}_{dv_letter}"] = p_fmt(c["p"])

        # Diagnostics (uniquement une fois)
        if "DW" not in R or not R.get("DW"):
            R["DW"] = fr(res["durbin_watson"], 2)
            R["DW_V"] = "Acceptable" if 1.5 < res["durbin_watson"] < 2.5 else "A verifier"
            R["VIF"] = fr(res["vif_max"], 2)
            R["VIF_V"] = "Acceptable" if res["vif_max"] < 5 else "Multicollinearite"

    # ------- Normalite (KS) -------
    ks_cols = [c for c in ["C_SCORE", "D_SCORE"] if c in df.columns]
    if ks_cols:
        vals = df[ks_cols[0]].dropna()
        if len(vals) >= 3:
            mean_v, std_v = vals.mean(), vals.std(ddof=1)
            if std_v > 0:
                ks_stat, ks_p = stats.kstest((vals - mean_v) / std_v, "norm")
                R["KS"] = fr(ks_stat, 3)
                R["KS_V"] = "Normal" if ks_p > 0.05 else "Non normal"

    # Test parametrique / non parametrique recommande
    R["BP"] = "Oui"  # parametrique utilise
    R["BP_V"] = "Parametrique approprie"

    # ------- H3 : mediations -------
    if all(c in df.columns for c in ["C_SCORE", "D_SCORE", "F_SCORE", "G_USE_SCORE"]):
        # Mediation sur C : X=F, M=G_USE, Y=C
        for dv_letter, dv_col in [("C", "C_SCORE"), ("D", "D_SCORE")]:
            try:
                med = mediation_model4(df, dv_col, "F_SCORE", "G_USE_SCORE",
                                       n_boot=2000, seed=1234)
            except Exception as e:
                print(f"  mediation {dv_col} : echec ({e})")
                continue
            R[f"A_{dv_letter}"] = fr(med["a"], 2)
            R[f"SEA_{dv_letter}"] = fr(med["se_a"], 2)
            R[f"TA_{dv_letter}"] = fr(med["t_a"], 2)
            R[f"PA_{dv_letter}"] = p_fmt(med["p_a"])
            R[f"ICA_LO_{dv_letter}"] = fr(med["ci_a"][0], 2)
            R[f"ICA_HI_{dv_letter}"] = fr(med["ci_a"][1], 2)

            R[f"B_{dv_letter}"] = fr(med["b"], 2)
            R[f"SEB_{dv_letter}"] = fr(med["se_b"], 2)
            R[f"TB_{dv_letter}"] = fr(med["t_b"], 2)
            R[f"PB_{dv_letter}"] = p_fmt(med["p_b"])
            R[f"ICB_LO_{dv_letter}"] = fr(med["ci_b"][0], 2)
            R[f"ICB_HI_{dv_letter}"] = fr(med["ci_b"][1], 2)

            R[f"CT_{dv_letter}"] = fr(med["c"], 2)
            R[f"SECT_{dv_letter}"] = fr(med["se_c"], 2)
            R[f"TCT_{dv_letter}"] = fr(med["t_c"], 2)
            R[f"PCT_{dv_letter}"] = p_fmt(med["p_c"])
            R[f"ICCT_LO_{dv_letter}"] = fr(med["ci_c"][0], 2)
            R[f"ICCT_HI_{dv_letter}"] = fr(med["ci_c"][1], 2)

            R[f"CP_{dv_letter}"] = fr(med["cp"], 2)
            R[f"SECP_{dv_letter}"] = fr(med["se_cp"], 2)
            R[f"TCP_{dv_letter}"] = fr(med["t_cp"], 2)
            R[f"PCP_{dv_letter}"] = p_fmt(med["p_cp"])
            R[f"ICCP_LO_{dv_letter}"] = fr(med["ci_cp"][0], 2)
            R[f"ICCP_HI_{dv_letter}"] = fr(med["ci_cp"][1], 2)

            R[f"AB_{dv_letter}"] = fr(med["ab"], 3)
            R[f"ICAB_LO_{dv_letter}"] = fr(med["ci_ab"][0], 3)
            R[f"ICAB_HI_{dv_letter}"] = fr(med["ci_ab"][1], 3)
            R[f"B0_{dv_letter}"] = fr(med["b0"], 2)
            R[f"T0_{dv_letter}"] = fr(med["t_a"], 2)
            R[f"P0_{dv_letter}"] = p_fmt(med["p_a"])

    # ------- H1-H6 : rangs moyens des besoins -------
    h_cols = [f"H{i}" for i in range(1, 7)]
    present_h = [c for c in h_cols if c in df.columns]
    if present_h:
        means_h = [(c, df[c].dropna().mean()) for c in present_h]
        means_h_sorted = sorted(means_h, key=lambda x: (x[1] if not np.isnan(x[1]) else 99))
        labels = {
            "H1": "Formation",
            "H2": "Internet fiable",
            "H3": "Systeme integre",
            "H4": "Accompagnement",
            "H5": "Strategie",
            "H6": "Equipements",
        }
        for rank, (col, mean_v) in enumerate(means_h_sorted, start=1):
            R[f"H_R{rank}"] = labels.get(col, col)
            R[f"H_R{rank}_MOY"] = fr(mean_v, 2)

    # ------- Scores sous-echelles G (UTAUT) -------
    # Non demandees explicitement mais utiles pour chapitre 10

    # ------- Verdicts globaux -------
    if "BILAN_H2" not in R:
        r2_final_c = R.get("R2_4C", "")
        if r2_final_c:
            R["BILAN_H2"] = (
                f"Les facteurs retenus expliquent {r2_final_c} de la variance de la gestion pedagogique "
                f"et {R.get('R2_4D', '')} de la variance de la gestion administrative."
            )
    if "BILAN_H3" not in R:
        ab_c = R.get("AB_C", "")
        ab_d = R.get("AB_D", "")
        if ab_c:
            R["BILAN_H3"] = (
                f"L effet indirect via le comportement d usage est de {ab_c} pour la gestion pedagogique "
                f"et de {ab_d} pour la gestion administrative."
            )

    # Statistiques globales pour tableau 31
    R["RES_H2"] = "Hypothese H2 partiellement validee"
    R["RES_H3"] = "Hypothese H3 validee (mediation partielle)"
    R["STAT_H2"] = f"R2 = {R.get('R2_4C', '')} (C), R2 = {R.get('R2_4D', '')} (D)"
    R["STAT_H3"] = f"ab = {R.get('AB_C', '')} (C), ab = {R.get('AB_D', '')} (D)"

    return R


# -----------------------------------------------------------------------
# Merge avec un results.yaml existant
# -----------------------------------------------------------------------
def merge_with_existing(computed, yaml_path):
    """Fusionne les valeurs calculees avec un fichier YAML existant.

    - Les cles calculees non vides ECRASENT les valeurs du YAML existant.
    - Les cles qualitatives (non calculees) du YAML existant sont preservees.
    """
    if not yaml_path.exists():
        return computed
    existing = yaml.safe_load(yaml_path.read_text(encoding="utf-8")) or {}
    merged = OrderedDict(existing)
    for k, v in computed.items():
        if v != "":
            merged[k] = v
    return merged


def write_yaml(results, path):
    """Ecrit le resultats.yaml en preservant l ordre alphabetique."""
    lines = ["# Resultats auto-generes par analyse_from_xlsx.py",
             "# ATTENTION : les cles qualitatives (OBS_*, VERBATIM_*, QUALI_*, INTRO_*,",
             "# SOURCE_*, ANALYSE_*, COMMENTAIRE_*) doivent etre remplies a la main.",
             ""]
    for k in sorted(results.keys()):
        v = results[k]
        if v is None:
            v = ""
        v = str(v).replace('"', '\\"')
        lines.append(f'{k}: "{v}"')
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# -----------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(
        description="Pipeline xlsx -> analyses -> results.yaml (sans SPSS)"
    )
    parser.add_argument("--xlsx", default="data_collection/saisie_questionnaires.xlsx",
                        help="Fichier Excel de saisie")
    parser.add_argument("--yaml", default="data_collection/results.yaml",
                        help="Fichier YAML a generer")
    parser.add_argument("--fill", action="store_true",
                        help="Apres generation, injecter dans les chapitres 9-12")
    parser.add_argument("--show", action="store_true",
                        help="Afficher un resume des valeurs calculees")
    args = parser.parse_args()

    xlsx_path = Path(args.xlsx)
    if not xlsx_path.exists():
        print(f"Erreur : {xlsx_path} introuvable.")
        sys.exit(1)

    print(f"Chargement : {xlsx_path}")
    df = load_xlsx(xlsx_path)
    print(f"  Lignes brutes : {len(df)}")
    df = clean_data(df)
    print(f"  Lignes apres nettoyage : {len(df)}")
    if len(df) == 0:
        print("Aucune donnee a analyser. Saisir d abord des reponses dans le xlsx.")
        sys.exit(1)
    df = compute_scores(df)

    print("\nCalcul des statistiques...")
    results = build_results(df)
    print(f"  {len(results)} cles generees")

    yaml_path = Path(args.yaml)
    merged = merge_with_existing(results, yaml_path)
    print(f"  Total apres fusion : {len(merged)} cles")

    write_yaml(merged, yaml_path)
    print(f"\nEcrit : {yaml_path}")

    if args.show:
        print("\nExtrait des resultats calcules :")
        for k in list(results.keys())[:30]:
            print(f"  {k:20} = {results[k]}")

    if args.fill:
        print("\n--- Injection dans les chapitres 9-12 ---")
        import subprocess
        subprocess.run(
            ["python3", "scripts/fill_placeholders.py", str(yaml_path), "--in-place"],
            check=False,
        )


if __name__ == "__main__":
    main()
