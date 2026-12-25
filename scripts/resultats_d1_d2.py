#!/usr/bin/env python3
"""Résultats de la thèse à partir des enquêtes D1 et D2.

1. python3 scripts/resultats_d1_d2.py calculer
   Lit Présentation-Data/Saisie_D2.xlsx (enquête principale) et le fichier de l'enquête exploratoire D1,
   sans les modifier. Écrit Présentation-Data/Resultats_D1_D2.xlsx : résultats, rapprochement D1-D2,
   contrôles, et la liste des textes à écrire à la main (ce qui y est déjà écrit est conservé).
2. python3 scripts/resultats_d1_d2.py inserer
   Remplit une COPIE du manuscrit dans data_private/manuscrit_rempli/. Le manuscrit n'est pas touché.
   Avec --ecrire, remplit le manuscrit lui-même, après une sauvegarde dans 99_ARCHIVES.
   Par défaut, les 51 profils D1 très semblables sont écartés ; --d1-complet les garde.

Les répondants de D1 et de D2 ne sont jamais additionnés : les questions diffèrent et une même personne
a pu répondre aux deux enquêtes. Les règles de calcul sont celles des sections 8.6 et 8.7 de la thèse.
"""
import argparse, datetime, os, re, shutil, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.diagnostic import het_breuschpagan, lilliefors, linear_reset
from statsmodels.stats.outliers_influence import variance_inflation_factor
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

THESE = Path(__file__).resolve().parents[1]; PROJET = THESE.parent
DONNEES = PROJET / "Présentation-Data"
G3 = ("P", "E", "S")                       # PAT, enseignants, étudiants
FEUILLES = {"P": "PAT", "E": "PE", "S": "ETU"}
Q, O = "acegik", "bdfhjl"                  # lignes quotidiennes et officielles de la question 4
COMMUNES = {"P": "kbedij", "E": "afcjkl", "S": "abchkj"}   # lignes UMG des lignes a à f de la fiche unique
MIN = 5                                    # aucune cellule de moins de cinq personnes
GRAINE = 2026
SEMBLABLE = .75                            # part de réponses communes à partir de laquelle deux fiches sont signalées

# ------------------------------------------------------------------ écriture des nombres
def fr(x, d=2):
    if x is None or not np.isfinite(x): return "--"
    s = f"{x:.{d}f}"; s = s[1:] if float(s) == 0 and s[0] == "-" else s
    return s.replace(".", ",")
def fp(p): return "--" if p is None or not np.isfinite(p) else ("< 0,001" if p < .001 else fr(p, 3))
def eff(n): return "0" if n == 0 else (f"< {MIN}" if n < MIN else str(int(n)))
def npct(n, t): return "--" if not t else ("0" if n == 0 else (f"< {MIN}" if n < MIN else f"{int(n)} ({fr(100*n/t,1)})"))
def moy(s, et=True):
    s = s.dropna(); return "--" if len(s) < MIN else (f"{fr(s.mean())} ({fr(s.std(ddof=1))})" if et else fr(s.mean()))

# ------------------------------------------------------------------ lecture et nettoyage de D2
TEXTE = {"q2_autre", "q6_nom", "q22_autre", "q23", "q24", "q1_fac", "q1_ville", "q13_autre", "q14"}
def lire(chemin, feuille):
    d = pd.read_excel(chemin, sheet_name=feuille, header=3, dtype=object)
    d = d[d.reference.astype(str).str.match(r"D2-") & ~d.reference.astype(str).str.contains(r"-P\d+$")]
    rep = [c for c in d.columns if re.match(r"(rempli|accord|q\d)", str(c)) and not (feuille == "AUTRE" and c == "q14") and c not in TEXTE - {"q14"}]
    if feuille != "AUTRE": rep = [c for c in rep if c != "q14"]
    for c in rep: d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d[d[[c for c in rep if c.startswith("q")]].notna().any(axis=1)].copy()
    return d.reset_index(drop=True)

def attendues(d, autre=False):
    """Colonnes de réponses attendues pour chaque fiche : renvoie (attendues, remplies)."""
    n = np.zeros(len(d)); r = np.zeros(len(d))
    def aj(cols, si=None):
        nonlocal n, r
        for c in cols:
            if c in d: k = np.ones(len(d), bool) if si is None else np.asarray(si); n += k; r += k & d[c].notna().values
    cols = [c for c in d.columns if re.match(r"q\d+[a-z]?$", str(c))]
    if autre:
        aj([c for c in cols if re.match(r"q(3|5|6|7|8|9|10|11|15|16)[a-z]?$", c)])
        for g, k in ((1, "pat"), (2, "pe"), (3, "etu")): aj([f"q4_{k}_{x}" for x in "abcdef"], d.q2 == g)
        aj(["q12a", "q12b"], d.q12_rien.isna()); b = "q13"
    else:
        aj([c for c in cols if re.match(r"q(2|3|4|5|6|7|8|10|11|12|13|14|15|16|19|21|25|26|27)[a-z]?$", c)])
        aj(["q9"], d.q8 != 5); u = d.q17_aucun.isna()
        aj([f"q17{x}" for x in "abcdef"] + [f"q18{x}" for x in "abcd"], u)
        aj(["q20a", "q20b"], d.q20_rien.isna()); b = "q22"
    n += 1; r += (d[[f"{b}{x}" for x in "abcdefghij"]].notna().sum(axis=1) == 3).values
    return n, r

def controler(d, nom, codes, journal, autre=False):
    """Fiches sans accord, codes impossibles, copies exactes et quasi-copies, fiches trop incomplètes."""
    bloque = []
    sans = (d.accord != 1); faux = 0
    for c in d.columns:
        if c in codes: faux += int((d[c].notna() & ~d[c].isin(codes[c])).sum())
    prof = [c for c in d.columns if re.match(r"q([4-9]|1\d|2[01])", str(c)) and pd.api.types.is_numeric_dtype(d[c])]
    X = d[prof].fillna(-1).values; plein = d[prof].notna().sum(axis=1).values >= 20
    copies = quasi = 0; groupes = []
    if len(X) > 1:
        a = np.array([(X == x).mean(axis=1) for x in X]); np.fill_diagonal(a, 0); a[:, ~plein] = 0; a[~plein] = 0
        copies = int((a == 1).any(axis=1).sum()); quasi = int((a >= SEMBLABLE).any(axis=1).sum()) - copies
        # deux personnes du même service ne se ressemblent guère plus que deux personnes quelconques, sauf remplissage collectif
        u = (d.q1_univ.astype(str) if autre else np.where(d.get("q1_service", pd.Series(np.nan, index=d.index)).notna(), "service " + d.get("q1_service", pd.Series(np.nan, index=d.index)).astype(str), "établissement " + d.q1_etab.astype(str)))
        u = pd.Series(np.asarray(u)); paires = lambda i: np.median(a[np.ix_(i, i)][np.triu_indices(len(i), 1)]); tout = paires(np.where(plein)[0]) if plein.sum() > 1 else 0
        for k in u.unique():
            i = np.where((u == k).values & plein)[0]
            if len(i) >= MIN and paires(i) > tout + .25: groupes.append(f"{str(k).replace('.0', '')} ({len(i)} fiches)")
    n, r = attendues(d, autre); incomplet = (r / n) < .8
    journal += [(nom, "Fiches saisies", len(d)), (nom, "Sans accord coché (écartées)", int(sans.sum())),
                (nom, "Plus de 20 % de réponses manquantes (écartées)", int((incomplet & ~sans).sum())),
                (nom, "Codes qui n'existent pas sur la fiche", faux), (nom, "Fiches identiques à une autre", copies),
                (nom, "Fiches dont les trois quarts des réponses sont celles d'une autre fiche", quasi), (nom, "Services où les réponses se ressemblent trop", "; ".join(groupes) or 0)]
    if faux: bloque.append(f"{nom} : {faux} code(s) impossible(s)")
    if copies: bloque.append(f"{nom} : {copies} fiches identiques à une autre")
    return d[~sans & ~incomplet].reset_index(drop=True), int((incomplet & ~sans).sum()), bloque

def lire_codes(chemin):
    out = {}
    for r in pd.read_excel(chemin, sheet_name="Codes", header=None, dtype=object).itertuples(index=False):
        f, v, c = str(r[0]), str(r[1]), str(r[5]).replace("\xa0", " ")
        k = [int(x) for x in re.findall(r"(?:^|; )(\d+) = ", c)]
        if "rang du besoin" in c: k = [1, 2, 3]
        if k: out.setdefault(f, {})[v] = set(k)
    return out

# ------------------------------------------------------------------ scores (section 8.7.2)
def score(d, cols, exclus=(8, 9), part=.5):
    X = d[cols].where(~d[cols].isin(exclus)); return X.mean(axis=1).where(X.notna().sum(axis=1) >= part * len(cols))
def regles(d, cols, part=.5):
    X = d[cols]; Y = (3 - X).where(X != 9, 0).where(X.notna()); return (Y.mean(axis=1) * 5).where(X.notna().sum(axis=1) >= part * 5)

def preparer(d, g, part=.5):
    s = pd.DataFrame(index=d.index); s["g"] = g; L = lambda q, x: [f"{q}{i}" for i in x]
    s["QUO"], s["OFF"] = score(d, L("q4", Q), part=part), score(d, L("q4", O), part=part)
    X = d[L("q4", O)].where(d[L("q4", O)] != 8); s["COR"] = (X - X.mean()).mean(axis=1).where(X.notna().sum(axis=1) >= 3)
    s["IN"], s["SA"] = score(d, L("q10", "abcde"), part=part), score(d, L("q12", "abcdef"), part=part)
    s["UT"], s["FA"], s["SO"] = (score(d, L("q14", x), part=part) for x in ("adg", "beh", "cfi"))
    s["RE"], s["FO"] = regles(d, L("q15", "abcde"), part), score(d, L("q16", "abcdef"), part=part)
    s["AP"] = score(d, L("q17", "abcdef"), part=part).where(d.q17_aucun.isna()); s["EF"] = score(d, L("q19", "abcdef"), part=part) - 3
    s["femme"] = d.q25.map({1: 1., 2: 0.}); s["age30"] = ((d.q26 == 4) if g == "S" else (d.q26 >= 2)).astype(float).where(d.q26.notna())
    s["ordi"] = (d.q7b != 4).astype(float).where(d.q7b.notna()); s["cx"] = (d.q8 == 1).astype(float).where(d.q8.notna())
    s["dep"] = d.q9.fillna(1).where(d.q9.notna() | (d.q8 == 5)); s["form"] = (d.q13 <= 2).astype(float).where(d.q13.notna())
    s["aide"] = (d.q11 == 1).astype(float).where(d.q11.notna())
    s["delai"], s["depl"] = d.q20a, d.q20b; s["outils"] = (5 - d.q21).where(d.q21 != 9)
    s["resp"] = d.q3; s["aucun"] = d.q17_aucun.notna()
    c = ((d[[f"q22{x}" for x in "abcdefghi"]]).notna().sum(axis=1) > 0); s["besoins_ok"] = c
    cent = d.q1_service.notna() if "q1_service" in d else pd.Series(False, index=d.index)
    s["unite"] = np.where(cent, "C" + d.get("q1_service", pd.Series(0, index=d.index)).astype(str), "E" + d.q1_etab.astype(str))
    s["U"] = np.where(cent, "A", d.q1_etab.map({1: "B", 2: "C", 7: "D"}).fillna("E"))
    s["ident"] = cent | d.q1_etab.notna()
    k = COMMUNES[g]; s["cQ"], s["cO"] = score(d, [f"q4{k[i]}" for i in (0, 2, 4)]), score(d, [f"q4{k[i]}" for i in (1, 3, 5)])
    return s

def tiers(vals):
    v = [x for x in vals if x is not None and np.isfinite(x)]; return np.mean(v) if len(v) == len(vals) and v else np.nan

# ------------------------------------------------------------------ outils statistiques
def alpha_omega(X):
    X = X.dropna(); k = X.shape[1]
    if len(X) < 30: return np.nan, np.nan
    a = k / (k - 1) * (1 - X.var(ddof=1).sum() / X.sum(axis=1).var(ddof=1))
    try:
        R = np.cov(X.values.T); h = np.diag(R) * .5
        for _ in range(500):                                    # un facteur, axes principaux itérés
            A = R.copy(); np.fill_diagonal(A, h); w, v = np.linalg.eigh(A); l = v[:, -1] * np.sqrt(max(w[-1], 0)); n = np.clip(l**2, 0, np.diag(R))
            if np.abs(n - h).max() < 1e-7: break
            h = n
        o = abs(l.sum())**2 / (abs(l.sum())**2 + (np.diag(R) - l**2).sum())
    except np.linalg.LinAlgError: o = np.nan
    return a, o

def apparie(q, o):
    d = (q - o).dropna(); n = len(d)
    if n < 10: return dict(n=n, e=np.nan, p=np.nan, s="--", d=np.nan, nl=np.nan, sk=np.nan)
    nl = stats.shapiro(d).pvalue if n < 50 else lilliefors(d)[1]; sk = stats.skew(d); t = stats.ttest_1samp(d, 0); w = stats.wilcoxon(d) if (d != 0).any() else None
    if nl < .05 and abs(sk) > 1 and w is not None: s, p = f"W = {fr(w.statistic,0)} ; p {'' if w.pvalue<.001 else '= '}{fp(w.pvalue)}", w.pvalue
    else: s, p = f"t({n-1}) = {fr(t.statistic)} ; p {'' if t.pvalue<.001 else '= '}{fp(t.pvalue)}", t.pvalue
    return dict(n=n, e=d.mean(), p=p, s=s, d=d.mean() / d.std(ddof=1), nl=nl, sk=sk)

BLOCS = [["gE", "gS", "femme", "age30"], ["IN", "ordi", "cx", "dep"], ["SA", "form", "UT", "FA", "SO"], ["aide", "RE", "FO"]]
def regression(D, y):
    cols = sum(BLOCS, []); X = D[[y, "unite"] + cols].dropna(); X = X[X.unite.map(X.unite.value_counts()) >= 1]
    if len(X) < 5 * len(cols): return None
    M, r2 = [], []; k = []
    for b in BLOCS: k = k + b; M.append(sm.OLS(X[y], sm.add_constant(X[k].astype(float), has_constant="add")).fit())
    def f(a, b): return b.rsquared - (a.rsquared if a else 0), (b.compare_f_test(a)[1] if a else b.f_pvalue)
    pas = [f(None if i == 0 else M[i - 1], m) for i, m in enumerate(M)]
    m = M[-1]; g = m.get_robustcov_results("cluster", groups=pd.factorize(X.unite)[0]); E = m.model.exog
    gr = [m.model.endog[X.unite.values == u] for u in X.unite.unique()]; gr = [x for x in gr if len(x) > 1]
    n0 = (sum(map(len, gr)) - sum(len(x)**2 for x in gr) / sum(map(len, gr))) / max(len(gr) - 1, 1); tot = np.concatenate(gr).mean()
    b = sum(len(x) * (x.mean() - tot)**2 for x in gr) / max(len(gr) - 1, 1); w = sum(((x - x.mean())**2).sum() for x in gr) / max(sum(map(len, gr)) - len(gr), 1)
    return dict(n=len(X), M=M, pas=pas, h2=f(M[1], M[3]), B=dict(zip(["const"] + cols, g.params)), SE=dict(zip(["const"] + cols, g.bse)), P=dict(zip(["const"] + cols, g.pvalues)),
                reset=linear_reset(m, power=2, use_f=True).pvalue, ks=lilliefors(m.resid)[1], bp=het_breuschpagan(m.resid, E)[1],
                vif=max(variance_inflation_factor(E, i) for i in range(1, E.shape[1])), cook=np.nanmax(m.get_influence().cooks_distance[0]),
                icc=max(0, (b - w) / (b + (n0 - 1) * w)), unites=X.unite.nunique(), res=m)

def mediation(D, x, m, y, B=5000):
    d = D[[x, m, y, "gE", "gS"]].dropna(); n = len(d)
    if n < 50 or d[x].std() == 0 or d[y].std() == 0: return dict(n=n, ab=np.nan, ic=(np.nan, np.nan), sig=None)
    z = lambda v: (v - v.mean()) / v.std(ddof=1); X, Mm, Y = (z(d[c].astype(float)).values for c in (x, m, y)); C = np.column_stack([np.ones(n), d.gE, d.gS]).astype(float)
    C = C[:, [0] + [j for j in (1, 2) if 0 < C[:, j].mean() < 1]]
    a = sm.OLS(Mm, np.column_stack([X, C])).fit(); b = sm.OLS(Y, np.column_stack([Mm, X, C])).fit(); t = sm.OLS(Y, np.column_stack([X, C])).fit()
    rng = np.random.default_rng(GRAINE); r = np.empty(B)
    for i in range(B):
        k = rng.integers(0, n, n); r[i] = np.linalg.lstsq(np.column_stack([X[k], C[k]]), Mm[k], rcond=None)[0][0] * np.linalg.lstsq(np.column_stack([Mm[k], X[k], C[k]]), Y[k], rcond=None)[0][0]
    ic = np.percentile(r, [2.5, 97.5]); ab = a.params[0] * b.params[0]
    L = lambda f, j: (f.params[j], f.bse[j], f.pvalues[j], tuple(f.conf_int()[j]))
    return dict(n=n, a=L(a, 0), b=L(b, 0), cp=L(b, 1), c=L(t, 0), ab=ab, se=r.std(ddof=1), p=min(1, 2 * min((r <= 0).mean(), (r >= 0).mean()) + 1 / B), ic=tuple(ic), sig=bool(ic[0] > 0 or ic[1] < 0))

# ------------------------------------------------------------------ calcul de tous les champs
BESOINS = dict(zip("abcdefghi", ["Connexion internet stable", "Formations pratiques", "Règles claires sur les outils", "Électricité de secours", "Aide technique rapide", "Démarches en ligne complètes", "Matériel en bon état", "Consultation avant le choix d'un outil", "Meilleur échange entre services"]))
SCORES = [("A", "QUO"), ("B", "OFF"), ("C", "IN"), ("D", "SA"), ("E", "UT"), ("F", "FA"), ("G", "SO"), ("H", "RE"), ("I", "FO"), ("J", "AP"), ("K", "EF")]

def calculer(chemin, journal):
    codes = lire_codes(chemin); D, F, bloque, ecartes = {}, {}, [], 0
    for g, f in FEUILLES.items():
        d = lire(chemin, f); F[f"saisies_{g}"] = len(d); D[g], e, b = controler(d, f, codes[f], journal); ecartes += e; bloque += b
    a = lire(chemin, "AUTRE"); saisA = len(a); A, e, b = controler(a, "AUTRE", codes["AUTRE"], journal, True); ecartes += e; bloque += b
    nU = sum(len(D[g]) for g in G3)
    if nU == 0: return None, bloque, None
    S = {g: preparer(D[g], g) for g in G3}; T = pd.concat(S.values(), ignore_index=True)
    T["gE"], T["gS"] = (T.g == "E").astype(float), (T.g == "S").astype(float); V = {}
    N = {g: len(D[g]) for g in G3}
    V.update(ENQ_RENDUS_UMG=str(sum(F[f"saisies_{g}"] for g in G3)), ENQ_RENDUS_EXT=str(saisA), ENQ_ECARTES=str(ecartes), ENQ_N=str(nU + len(A)), ENQ_N_UMG=str(nU), ENQ_N_EXT=str(len(A)))
    # tableau 22
    def l22(cle, f, gr, ens=True):
        t = 0; n = 0
        for g in gr: k = int(f(D[g]).sum()); V[f"T22_{cle}_{g}"] = npct(k, N[g]); t += k; n += N[g]
        if ens: V[f"T22_{cle}_T"] = npct(t, n)
    for g in G3: V[f"T22_N_{g}"] = eff(N[g])
    V["T22_N_T"] = str(nU); l22("F", lambda d: d.q25 == 1, G3); l22("H", lambda d: d.q25 == 2, G3); l22("X", lambda d: d.q25.isna() | (d.q25 == 9), G3)
    for i in range(1, 5):
        l22(f"A{i}", lambda d: d.q26 == i, "PE"); l22(f"B{i}", lambda d: d.q26 == i, "S", False); l22(f"C{i}", lambda d: d.q27 == i, "PE")
    for i in range(1, 4): l22(f"D{i}", lambda d: d.q2 == i, "E", False)
    for i, k in enumerate([(1, 2), (3,), (4, 5), (6, 7)], 1): l22(f"E{i}", lambda d: d.q2.isin(k), "S", False)
    l22("R1", lambda d: d.q3 == 1, "PE"); l22("R2", lambda d: d.q3 == 1, "S", False)
    # tableau 23
    for u in "ABCDE":
        k = {g: int(((S[g].U == u) & S[g].ident).sum()) for g in G3}
        for g in G3:
            if not (u == "A" and g != "P"): V[f"T23_{u}_{g}"] = eff(k[g])
        V[f"T23_{u}_T"] = eff(sum(k.values())); V[f"T23_{u}_X"] = "--" if 0 < sum(k.values()) < MIN else fr(100 * sum(k.values()) / nU, 1)
    for i, g in enumerate(G3, 1): V[f"T23_U_{g}"] = eff(N[g]); V[f"T23_V_{g}"] = eff(int((A.q2 == i).sum()))
    V["T23_U_T"], V["T23_V_T"] = str(nU), eff(len(A))
    for i, k in enumerate(("TANA", "FIANAR", "ANTSIRANANA", "TOLIARA", "TOAMASINA"), 1): V[f"ENQ_N_{k}"] = eff(int((A.q1_univ == i).sum()))
    # pourcentages et moyennes par groupe, avec un ensemble à poids égaux
    def pc(nom, f, gr=G3, ens=True):
        r = []
        for g in gr:
            v = f(D[g]).dropna(); x = 100 * v.mean() if len(v) >= MIN else np.nan; r.append(x); V[f"{nom}_{g}"] = fr(x, 1)
        if ens: V[f"{nom}_T"] = fr(tiers(r), 1)
    def ms(nom, col, gr=G3, ens=True, src=None):
        r = []
        for g in gr: s = (src(D[g]) if src else S[g][col]).dropna(); r.append((s.mean(), s.var(ddof=0)) if len(s) >= MIN else (np.nan, np.nan)); V[f"{nom}_{g}"] = moy(s)
        if ens: m = tiers([x[0] for x in r]); e = np.sqrt(tiers([x[1] + (x[0] - m)**2 for x in r])); V[f"{nom}_T"] = "--" if np.isnan(m) else f"{fr(m)} ({fr(e)})"
    dans = lambda q, k, ex=(): lambda d: d[q].isin(k).astype(float).where(d[q].notna() & ~d[q].isin(ex))
    for i, x in enumerate("ABCDEF"): pc(f"T24_{x}", dans(f"q12{'abcdef'[i]}", (3, 4)))
    ms("T24_M", "SA"); pc("T24_F1", dans("q13", (1, 2))); pc("T24_F2", dans("q13", (3,))); pc("T24_F3", dans("q13", (4,)))
    for i in range(1, 5): pc(f"T25_O{i}", dans("q7b", (i,)))
    for i in range(1, 6): pc(f"T25_C{i}", dans("q8", (i,))); pc(f"T25_I{i}", dans(f"q10{'abcde'[i-1]}", (3, 4, 5)))
    paie = lambda m: lambda d: (d.q9 >= m).astype(float).where(d.q9.notna() | (d.q8 == 5)); pc("T25_D1", paie(2)); pc("T25_D2", paie(4)); ms("T25_M", "IN")
    pc("ENQ_SANS_TEL", dans("q7a", (4,)), ens=False)
    for i in range(1, 7): pc(f"T26_A{i}", dans("q11", (i,))); pc(f"T26_F{i}", dans(f"q16{'abcdef'[i-1]}", (4, 5), (9,)))
    for i in range(1, 6): pc(f"T26_R{i}", dans(f"q15{'abcde'[i-1]}", (1,)))
    R5 = [f"q15{x}" for x in "abcde"]; pc("T26_R9", lambda d: (d[R5] == 9).sum(axis=1) / d[R5].notna().sum(axis=1).replace(0, np.nan)); ms("T26_RM", "RE"); ms("T26_FM", "FO"); pc("ENQ_SAUV", dans("q15f", (1,)), "PE", False)
    # tableau 27
    P = pd.concat([D[g] for g in G3], ignore_index=True)
    for k, q, l in (("SA", "q12", "abcdef"), ("UT", "q14", "adg"), ("FA", "q14", "beh"), ("SO", "q14", "cfi"), ("FO", "q16", "abcdef"), ("AP", "q17", "abcdef")):
        X = P[[q + i for i in l]]; al, om = alpha_omega(X.where(X != 9)); V[f"T27_{k}_A"], V[f"T27_{k}_O"] = fr(al), fr(om); V[f"T27_{k}_D"] = "--" if np.isnan(al) else ("Conservée" if min(al, om) >= .70 else "À examiner")
    # tableaux 28 et 29
    pers = T[T.g != "S"]
    for l, c in SCORES:
        s = T[c].dropna(); r = [S[g][c].dropna() for g in G3]; m = tiers([x.mean() if len(x) >= MIN else np.nan for x in r]); e = np.sqrt(tiers([x.var(ddof=0) + (x.mean() - m)**2 if len(x) >= MIN else np.nan for x in r]))
        V.update({f"T28_{l}N": str(len(s)), f"T28_{l}M": fr(m), f"T28_{l}E": fr(e), f"T28_{l}I": fr(s.min()), f"T28_{l}X": fr(s.max())})
        for g in G3: V[f"T29_{l}{g}"] = moy(S[g][c])
        V[f"T29_{l}R"], V[f"T29_{l}A"] = moy(pers[pers.resp == 1][c]), moy(pers[pers.resp == 2][c])
    for g in G3: V[f"T29_N{g}"] = eff(N[g])
    V["T29_NR"], V["T29_NA"] = eff(int((pers.resp == 1).sum())), eff(int((pers.resp == 2).sum()))
    pc("T30_U", dans("q6f", (4, 5))); pc("T30_V", dans("q12e", (3, 4))); pc("T30_R", dans("q15d", (1,))); pc("T30_A", dans("q18d", (2, 3, 4, 5)))
    # tableaux 31 à 34
    for t, L in (("T31", Q), ("T33", O)):
        for g in G3:
            for i, x in enumerate(L, 1):
                s = D[g][f"q4{x}"]; s = s[s.notna() & (s != 8)]; k = f"{t}_{g}{i}_"; ok = len(s) >= MIN
                V.update({k + "N": eff(len(s)), k + "M": fr(s.mean()) if ok else "--", k + "E": fr(s.std(ddof=1)) if ok else "--", k + "X": fr(100 * (s >= 4).mean(), 1) if ok else "--"})
    for g in G3:
        for k, q in (("QUO", "q5a"), ("OFF", "q5b")): V[f"ENQ_AVANT_{k}_{g}"] = moy(D[g][q].where(D[g][q] != 8), False)
        adm = {"P": "abcdeghil", "E": "jkl", "S": "dl"}[g]; ped = [x for x in "abcdefghijkl" if x not in adm]
        V[f"ENQ_PED_{g}"], V[f"ENQ_ADM_{g}"] = moy(score(D[g], [f"q4{x}" for x in ped]), False), moy(score(D[g], [f"q4{x}" for x in adm]), False)
    for i in range(1, 6): pc(f"T32_U{i}", dans(f"q6{'abcde'[i-1]}", (4, 5)))
    for i in range(1, 4): pc(f"T32_C{i}", dans(f"q18{'abc'[i-1]}", (2, 3, 4, 5)), "PE"); pc(f"T32_C{i+3}", dans(f"q18{'abc'[i-1]}", (2, 3, 4, 5)), "S", False)
    def m1(nom, q, gr=G3):
        r = [(lambda s: s.mean() - 3 if len(s) >= MIN else np.nan)(D[g][q].where(D[g][q] != 9).dropna()) for g in gr]
        for g, x in zip(gr, r): V[f"{nom}_{g}"] = fr(x)
        V[f"{nom}_T"] = fr(tiers(r))
    for i in range(1, 7): m1(f"T34_E{i}", f"q19{'abcdef'[i-1]}")
    ms("T34_M", "EF"); m1("T34_E7", "q19g", "PE"); pc("T34_D1", dans("q20a", (1, 2))); pc("T34_D2", dans("q20a", (5, 6))); pc("T34_D3", dans("q20b", (2, 3, 5)))
    for k, c in (("O1", (1,)), ("O2", (2,)), ("O3", (3, 4)), ("O9", (9,))): pc(f"T34_{k}", dans("q21", c))
    V["ENQ_N_DOCUMENT"] = str(int(P.q20a.notna().sum()))
    # tableau 35
    for u in "ABCDE":
        s = T[(T.U == u) & T.ident]; V[f"T35_{u}N"] = eff(len(s))
        for l, c in (("Q", "QUO"), ("O", "OFF"), ("C", "COR"), ("A", "AP"), ("E", "EF")): V[f"T35_{u}{l}"] = moy(s[c], False)
    # tableau 36
    autres = {}
    for i, (g, k) in enumerate(zip(G3, ("pat", "pe", "etu"))):
        a = A[A.q2 == i + 1]; s = pd.DataFrame(dict(cQ=score(a, [f"q4_{k}_{x}" for x in "ace"]), cO=score(a, [f"q4_{k}_{x}" for x in "bdf"]), IN=score(a, [f"q7{x}" for x in "abcde"]), form=(a.q8 <= 2).astype(float).where(a.q8.notna()),
                         RE=regles(a, [f"q9{x}" for x in "abcde"]), FO=score(a, [f"q10{x}" for x in "abcdef"]), EF=score(a, [f"q11{x}" for x in "abcdef"]) - 3)); autres[g] = s
        for j, x in ((2 * i + 1, S[g]), (2 * i + 2, s)):
            V[f"T36_A{j}"] = eff(len(x)); V[f"T36_D{j}"] = moy(x.cQ - x.cO, False); V[f"T36_F{j}"] = fr(100 * x.form.mean(), 1) if x.form.notna().sum() >= MIN else "--"
            for l, c in (("B", "cQ"), ("C", "cO"), ("E", "IN"), ("G", "RE"), ("H", "FO"), ("I", "EF")): V[f"T36_{l}{j}"] = moy(x[c], False)
    # tableau 37 : points pour 100 répondants, un tiers par groupe
    pts, cit = {}, {}
    for g in G3:
        X = D[g][[f"q22{x}" for x in "abcdefghij"]]; X = X[X.notna().any(axis=1)]; X.columns = list("abcdefghij"); X = X[list("abcdefghi")]; pts[g] = (4 - X).fillna(0).mean() * 100; cit[g] = X.notna().mean() * 100
    tp, tc = sum(pts.values()) / 3, sum(cit.values()) / 3; rg = {g: pts[g].rank(ascending=False, method="min") for g in G3}
    for i, b in enumerate(tp.sort_values(ascending=False, kind="stable").index, 1): V.update({f"T37_{i}B": BESOINS[b], f"T37_{i}N": fr(tp[b], 0), f"T37_{i}X": fr(tc[b], 1), **{f"T37_{i}{g}": str(int(rg[g][b])) if np.isfinite(rg[g][b]) else "--" for g in G3}})
    V["ENQ_AUTRES_BESOINS"] = eff(int(P.q22j.notna().sum()))
    # tableau 38 : H1
    H = {}
    for l, s in [("T", T)] + [(g, S[g]) for g in G3]:
        r = apparie(s.QUO, s.OFF); k = s[s.QUO.notna() & s.OFF.notna()]; r["q"], r["o"] = (tiers([k[k.g == g][c].mean() for g in G3]) if l == "T" else k[c].mean() for c in ("QUO", "OFF")); H[l] = r
    v = pd.concat(autres.values()); r = apparie(v.cQ, v.cO); k = {g: x[x.cQ.notna() & x.cO.notna()] for g, x in autres.items()}; r["q"], r["o"] = tiers([x.cQ.mean() for x in k.values()]), tiers([x.cO.mean() for x in k.values()]); H["V"] = r
    for l, r in H.items(): V.update({f"T38_{l}N": str(r["n"]), f"T38_{l}Q": fr(r["q"]), f"T38_{l}O": fr(r["o"]), f"T38_{l}E": fr(r["q"] - r["o"]), f"T38_{l}S": r["s"], f"T38_{l}D": fr(r["d"])})
    # tableau 39
    def cor(a, b):
        if a == b: return "1"
        x = T[[a, b]].dropna()
        if len(x) < 30 or x[a].std() == 0 or x[b].std() == 0: return "--"
        r, p = stats.pearsonr(x[a], x[b]); return fr(r) + r"\*" * ((p < .05) + (p < .01) + (p < .001))
    CO = {"Q": "QUO", "O": "OFF", "A": "AP", "E": "EF"}
    for l in ("IN", "SA", "UT", "FA", "SO", "RE", "FO", "OF", "AP", "EF"):
        for k, c in CO.items(): V[f"T39_{l}_{k}"] = cor({"OF": "OFF"}.get(l, l), c)
    C = T[["IN", "SA", "UT", "FA", "SO", "RE", "FO"]].corr().abs().values; np.fill_diagonal(C, 0); V["ENQ_R_MAX"] = fr(np.nanmax(C))
    # tableaux 40 à 42 : H2
    reg = {"O": regression(T, "OFF"), "Q": regression(T, "QUO")}
    for (k, r), c in zip(reg.items(), ("ABC", "DEF")):
        if not r: continue
        V.update({f"T40_N_{k}": f"p {'' if r['ks']<.001 else '= '}{fp(r['ks'])}", f"T40_H_{k}": f"p {'' if r['bp']<.001 else '= '}{fp(r['bp'])}", f"T40_V_{k}": fr(r["vif"]), f"T40_C_{k}": fr(r["cook"], 3), f"T40_S_{k}": f"{fr(100*r['icc'],1)} %"})
        for i, (m, (dr, p)) in enumerate(zip(r["M"], r["pas"]), 1): V.update({f"T41_{i}{c[0]}": fr(m.rsquared, 3), f"T41_{i}{c[1]}": fr(dr, 3), f"T41_{i}{c[2]}": fp(p)})
        V.update({f"T41_5{c[1]}": fr(r["h2"][0], 3), f"T41_5{c[2]}": fp(r["h2"][1])})
        for l, x in (("G1", "gE"), ("G2", "gS"), ("F", "femme"), ("A", "age30"), ("IN", "IN"), ("OR", "ordi"), ("CX", "cx"), ("DP", "dep"), ("SA", "SA"), ("FM", "form"), ("UT", "UT"), ("FA", "FA"), ("SO", "SO"), ("AI", "aide"), ("RE", "RE"), ("FO", "FO")):
            V[f"T42_{l}_{'A' if k=='O' else 'C'}"] = f"{fr(r['B'][x])} ({fr(r['SE'][x])})"; V[f"T42_{l}_{'B' if k=='O' else 'D'}"] = fp(r["P"][x])
    if all(reg.values()):
        a, b = reg["O"], reg["Q"]; V["T40_N_D"] = "Acceptable" if min(a["ks"], b["ks"]) >= .05 else "À lire avec le graphique"; V["T40_H_D"] = "Erreurs types robustes et groupées"
        V["T40_V_D"] = "Acceptable" if max(a["vif"], b["vif"]) < 5 else "À corriger"; V["T40_C_D"] = "Acceptable" if max(a["cook"], b["cook"]) < 1 else "Points à examiner"; V["T40_S_D"] = "Erreurs types groupées"
    # tableaux 43 et 44 : H3
    e = lambda s, a, b: (s - a) / (b - a); T["COND"] = (e(T.SA, 1, 4) + T.form + e(T.RE, 0, 10) + e(T.FO, 1, 5)) / 4
    M = mediation(T, "COND", "AP", "EF"); V["ENQ_N_H3"], V["ENQ_SANS_OUTIL"] = str(M["n"]), eff(int(T.aucun.sum())); ic = lambda t: f"[{fr(t[0])} ; {fr(t[1])}]"
    if M["sig"] is not None:
        for l, k in (("A", "a"), ("B", "b"), ("C", "cp"), ("T", "c")): b, s, p, i = M[k]; V.update({f"T43_{l}_B": fr(b), f"T43_{l}_E": fr(s), f"T43_{l}_P": fp(p), f"T43_{l}_I": ic(i)})
        V.update({"T43_M_B": fr(M["ab"]), "T43_M_E": fr(M["se"]), "T43_M_P": fp(M["p"]), "T43_M_I": ic(M["ic"])})
    for i, (x, y) in enumerate((("SA", "EF"), ("form", "EF"), ("RE", "EF"), ("FO", "EF"), ("COND", "OFF"), ("COND", "delai"), ("COND", "depl"), ("COND", "outils")), 1):
        r = mediation(T, x, "AP", y, 2000); V.update({f"T44_{i}_N": str(r["n"]), f"T44_{i}_E": fr(r["ab"]), f"T44_{i}_I": "--" if r["sig"] is None else ic(r["ic"]), f"T44_{i}_L": "Effectif insuffisant" if r["sig"] is None else ("Significatif" if r["sig"] else "Non significatif")})
    # tableau 45 : décisions selon les critères fixés avant l'enquête
    h = H["T"]
    if np.isfinite(h["p"]): V["T45_H1_R"] = f"Écart de {V['T38_TE']} ; p {'' if h['p']<.001 else '= '}{fp(h['p'])}"; V["T45_H1_D"] = "Confirmée" if h["q"] > h["o"] and h["e"] > 0 and h["p"] < .05 else "Non confirmée"
    if reg["O"]: dr, p = reg["O"]["h2"]; V["T45_H2_R"] = f"ΔR² = {fr(dr,3)} ; p {'' if p<.001 else '= '}{fp(p)}"; V["T45_H2_D"] = "Fortement confirmée" if dr >= .10 and p < .05 else ("Partiellement validée" if p < .05 else "Non confirmée")
    if M["sig"] is not None:
        V["T45_H3_R"] = f"Effet indirect de {fr(M['ab'])} ; IC {ic(M['ic'])}"; V["T45_H3_D"] = ("Confirmée, médiation " + ("partielle" if M["cp"][2] < .05 else "complète")) if M["sig"] and M["ab"] > 0 else "Non confirmée"
    return V, bloque, dict(D=D, S=S, T=T, reg=reg, H=H)

# ------------------------------------------------------------------ enquête exploratoire D1
D1_FICHIER = DONNEES / "Fiche d'enquete-D1-Ajour.xlsx"
def profils_semblables(d, lik):
    """Services de cinq profils ou plus où deux personnes diffèrent, en médiane, sur 15 énoncés ou moins (37 ailleurs)."""
    out = pd.Series(False, index=d.index); X = d[lik].astype(float).fillna(-1).values
    for _, i in d.groupby(d.A4.astype(str).str.strip().str.lower()).indices.items():
        if len(i) >= 5 and np.median([(X[a] != X[b]).sum() for k, a in enumerate(i) for b in i[k + 1:]]) <= 15: out.iloc[i] = True
    return out
def lire_d1():
    d = pd.read_excel(D1_FICHIER, dtype=object); d.columns = [str(c).strip().lstrip("\ufeff") for c in d.columns]; brut = len(d)
    code = lambda c: (re.match(r"\s*([A-K]\d+[a-z]?)\.", c) or [None, c])[1]; d.columns = [code(c) for c in d.columns]
    lik = [c for c in d.columns if re.match(r"[BCDEGHJ]\d", str(c)) and pd.to_numeric(d[c], errors="coerce").notna().mean() > .8]
    for c in lik: d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d[~d[lik].astype(str).agg("|".join, axis=1).duplicated()].reset_index(drop=True)   # décision de l'auteur : une copie par profil
    d["g"] = d["Catégorie"].map(lambda x: {"PAT": "P", "PE": "E"}.get(str(x).strip(), "S")); v2 = d.A9.isin(["Faible", "Moyen", "Bon", "Très bon"])
    d["bloc"] = v2 & profils_semblables(d, lik); d["v"] = np.where(v2, 2, 1); return d, brut

# thème ; D1 : variable et libellé court ; D2 : variable, codes retenus, libellé court ; groupes ; proximité des deux questions
RAPPRO = [
 ("Internet", "B2a", "La connexion est fiable", "q10b", (1, 2), "Gêné par internet moins d'une fois par semaine", "PE", "Même thème"),
 ("Électricité", "B7", "Les coupures perturbent mes activités", "q10a", (3, 4, 5), "Gêné par une coupure chaque semaine ou plus", "PE", "Même thème"),
 ("Aide technique", "B4", "Le support est accessible en cas de panne", "q11", (1,), "Un service de l'université aide en cas de blocage", "PE", "Même thème"),
 ("Formation", "E2", "J'ai bénéficié d'une formation spécifique", "q13", (1, 2), "A suivi une formation de l'université en trois ans", "PE", "Proche"),
 ("Bureautique", "E1", "Je maîtrise les logiciels de bureautique", "q12b", (3, 4), "Crée seul un tableau qui calcule les totaux", "PE", "Même thème"),
 ("Dépannage", "E3", "Je sais résoudre les problèmes courants", "q12f", (3, 4), "Règle seul un problème simple de connexion", "PE", "Proche"),
 ("Gain de temps", "G2", "Permet de gagner du temps", "q14a", (4, 5), "Avec eux, je travaille plus vite", "PE", "Très proche"),
 ("Facilité", "G4", "Les outils sont faciles à utiliser", "q14b", (4, 5), "Je m'en sers sans effort", "PE", "Très proche"),
 ("Valorisation", "G6", "L'institution valorise l'usage du numérique", "q14i", (4, 5), "Savoir s'en servir est bien vu ici", "PE", "Proche"),
 ("Horaires", "C3", "Les emplois du temps passent par des outils numériques", {"P": "q4k", "E": "q4a"}, (4, 5), "Annonce un changement d'horaire surtout en numérique", "PE", "Proche"),
 ("Inscriptions", "C1", "Les inscriptions sont gérées numériquement", "q4f", (4, 5), "Inscrit un étudiant surtout en numérique", "P", "Proche"),
 ("Courrier", "D4", "Les courriers officiels circulent en numérique", "q4b", (4, 5), "Enregistre le courrier surtout en numérique", "P", "Proche"),
 ("Signature", "D7", "La signature électronique est utilisée", "q4d", (4, 5), "Fait signer un document surtout en numérique", "P", "Très proche"),
 ("Archives", "D5", "Les archives sont accessibles électroniquement", "q4l", (4, 5), "Classe les dossiers terminés surtout en numérique", "P", "Proche"),
 ("Supports de cours", "C6", "Les supports sont partagés numériquement", "q4c", (4, 5), "Donne ses supports surtout en numérique", "E", "Très proche"),
 ("Notes", "C2", "Les notes sont diffusées par voie numérique", "q4f", (4, 5), "Remet les notes à la scolarité surtout en numérique", "E", "Même thème"),
 ("Délibérations", "C7", "Les délibérations sont dématérialisées", "q4h", (4, 5), "Valide les résultats surtout en numérique", "E", "Très proche"),
 ("Usage de l'IA", "J2", "J'utilise l'IA au moins une fois par semaine", "q6f", (4, 5), "Utilise une IA chaque semaine ou plus souvent", "PE", "Très proche"),
 ("Besoin de formation", "H5:H1", "Citée parmi trois priorités sur huit", "q22b", (1, 2, 3), "Citée parmi trois besoins sur neuf", "PE", "Proche"),
 ("Besoin de connexion", "H5:H2", "Citée parmi trois priorités sur huit", "q22a", (1, 2, 3), "Citée parmi trois besoins sur neuf", "PE", "Proche"),
]
# champs que le programme ne calcule pas : commentaires, entretiens, observations, décompte des fiches remises
MANUEL = r"(D1_DECISION$|COM_|EXT_|T4[67]_|T40_L|NB_PAGES$|ENQ_(ABSTRACT_RESULTS|RESUME_RESULTATS|BILAN_H[23]|DESACCORD|DOMAINES|ENTRETIENS|KAPPA|OBSERVATIONS|PART_CODEUR|REMIS_|RETOUR_))"
def rapprocher(d1, D):
    L = []
    for i, (th, a, la, b, cod, lb, gr, prox) in enumerate(RAPPRO, 1):
        r = dict(i=i, theme=th, d1=a.split(":")[0], l1=la, l2=lb, prox=prox, d2=b if isinstance(b, str) else "q4k ou q4a")
        for g in "PE":
            if g not in gr: continue
            for suf, x in (("", d1[d1.g == g]), ("s", d1[(d1.g == g) & ~d1.bloc])):
                s = x.H5.astype(str).str.contains(rf"{a[3:]}\s*:").astype(float) if a.startswith("H5:") else (x[a] >= 4).astype(float).where(x[a].notna())
                r[f"d1{g}{suf}"] = 100 * s.mean() if s.notna().sum() >= MIN else np.nan; r[f"p_d1{g}{suf}"] = s.sum() < 5
            if D is not None:
                q = b if isinstance(b, str) else b[g]; s = D[g][q]; s = s if q.startswith("q22") else s[s.notna() & (s != (8 if q.startswith("q4") else 9))]; r[f"d2{g}"] = 100 * s.isin(cod).mean() if len(s) >= MIN else np.nan; r[f"p_d2{g}"] = s.isin(cod).sum() < 5
        L.append(r)
    return L

# ------------------------------------------------------------------ classeur des résultats
SORTIE = DONNEES / "Resultats_D1_D2.xlsx"
def manuscrits(): return [p for p in sorted((THESE / "manuscript").glob("*.md"))]
def champs():
    """Champs du manuscrit, dans l'ordre des chapitres, avec la phrase qui les entoure."""
    out = {}
    for p in manuscrits():
        if p.name == "these-complet.md": continue
        for l in p.read_text(encoding="utf8").split("\n"):
            for m in re.finditer(r"\{\{([A-Z0-9_]+)\}\}", l):
                if m[1] not in out: out[m[1]] = (p.name, re.sub(r"\s+", " ", l[max(0, m.start() - 130):m.end() + 60]).strip())
    return out
def deja_ecrits(sortie):
    if not Path(sortie).exists(): return {}
    ws = load_workbook(sortie)["À écrire"]; return {r[0]: r[3] for r in ws.iter_rows(min_row=4, values_only=True) if r[0] and r[3] not in (None, "")}

def classeur(V, L, journal, sortie, d1):
    ecrit = deja_ecrits(sortie); C = champs(); V = V or {}; wb = Workbook(); gras = Font(name="Arial", size=10, bold=True); nor = Font(name="Arial", size=10); gris = PatternFill("solid", fgColor="E7E7E7"); jaune = PatternFill("solid", fgColor="FFF9DB")
    def feuille(ws, titre, note, tete, lignes, larg):
        ws["A1"], ws["A2"] = titre, note; ws["A1"].font = Font(name="Arial", size=13, bold=True); ws["A2"].font = nor; ws.append(tete) if tete else None
        for r in lignes: ws.append(r)
        for row in ws.iter_rows(min_row=3):
            for c in row: c.font = nor; c.alignment = Alignment(wrap_text=True, vertical="top")
            haut = max((sum(-(-len(x) // max(1, int(larg.get(c.column_letter, 13) * .95))) for x in str(c.value).split("\n")) for c in row if c.value is not None), default=1)
            ws.row_dimensions[row[0].row].height = 13.5 * max(1, haut) + 3
            for c in row:
                if isinstance(c.value, (int, float)) or c.value == "< 5 pers.": c.alignment = Alignment(horizontal="center", vertical="top")
        if tete:
            for c in ws[3]: c.font, c.fill = gras, gris
            ws.print_title_rows = "3:3"
            ws.freeze_panes = "A4"
        for k, w in larg.items(): ws.column_dimensions[k].width = w
        ws.page_setup.orientation = "landscape"; ws.page_setup.paperSize = 9; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    n2 = V.get("ENQ_N", "0"); ws = wb.active; ws.title = "Mode d'emploi"
    feuille(ws, "Résultats des enquêtes D1 et D2", f"Fichier créé par scripts/resultats_d1_d2.py le {datetime.date.today():%d/%m/%Y}. Fiches D2 valides : {n2}.", None, [[""], ["Feuille « D1 et D2 »", "Les questions proches des deux enquêtes, côte à côte. Les personnes ne sont pas additionnées."], ["Feuille « Résultats D2 »", "Les valeurs calculées pour chaque champ de la thèse. Ne pas les corriger ici : corriger Saisie_D2.xlsx, puis relancer le calcul."],
        ["Feuille « À écrire »", "Les commentaires, extraits d'entretiens et valeurs que le programme ne peut pas calculer. Écrire dans la colonne jaune. Un nouveau calcul garde ces textes."], ["Feuille « Contrôles »", "Fiches écartées, codes impossibles, fiches trop semblables."], ["Ordre du travail", "1. Saisir D2. 2. Calculer. 3. Corriger les points signalés. 4. Écrire les commentaires. 5. Insérer dans une copie de la thèse. 6. Relire, puis écrire dans la thèse."]], {"A": 30, "B": 110})
    z = lambda r, k: None if r.get(k) is None or not np.isfinite(r[k]) else ("< 5 pers." if r["p_" + k] else round(float(r[k])))
    feuille(wb.create_sheet("D1 et D2"), "Rapprochement des enquêtes D1 et D2, en % de chaque groupe", "D1 : réponses 4 ou 5 sur 5. « Sans les 3 services » : sans les 51 profils très semblables. D2 : réponses indiquées. « < 5 pers. » : moins de cinq personnes.", ["Thème", "Question D1", "Énoncé D1", "D1 PAT", "D1 PAT sans les 3 services", "D1 enseignants", "D1 enseignants sans les 3 services", "Question D2", "Mesure D2", "D2 PAT", "D2 enseignants", "Proximité des questions"],
        [[r["theme"], r["d1"], r["l1"], z(r, "d1P"), z(r, "d1Ps"), z(r, "d1E"), z(r, "d1Es"), r["d2"], r["l2"], z(r, "d2P"), z(r, "d2E"), r["prox"]] for r in L], dict(zip("ABCDEFGHIJKL", (20, 10, 38, 10, 14, 13, 16, 12, 40, 10, 13, 15))))
    calc = [(k, c, V[k]) for k, (c, _) in C.items() if k in V]; feuille(wb.create_sheet("Résultats D2"), "Valeurs calculées pour les champs de la thèse", "Vide tant que Saisie_D2.xlsx ne contient aucune fiche valide." if not calc else f"{len(calc)} champs calculés.", ["Champ", "Chapitre", "Valeur"], calc, {"A": 26, "B": 44, "C": 44})
    man = [(k, c, x, ecrit.get(k)) for k, (c, x) in C.items() if k not in V and not re.match(r"D[12]_\d+_[PE]$", k) and (V or re.match(MANUEL, k))]
    ws = wb.create_sheet("À écrire"); feuille(ws, "Textes et valeurs à écrire à la main", "Écrire dans la colonne jaune, en phrases complètes, d'après les résultats réels.", ["Champ", "Chapitre", "Place dans le texte", "Texte ou valeur"], man, {"A": 28, "B": 36, "C": 70, "D": 70})
    for c in ws["D"][3:]: c.fill = jaune
    feuille(wb.create_sheet("Contrôles"), "Contrôles avant l'analyse", "Un point signalé se règle dans Saisie_D2.xlsx, avec les fiches papier.", ["Feuille", "Contrôle", "Nombre"], journal, {"A": 14, "B": 60, "C": 12}); wb.save(sortie); return len(calc), len(man), len(ecrit)

def inserer(sortie, V, L, bloque, ecrire, dossier, tous):
    if not V: sys.exit("Aucune fiche D2 valide : rien à insérer.")
    if bloque and ecrire: sys.exit("Écriture refusée, points à régler d'abord :\n  " + "\n  ".join(bloque))
    val = {**V, **{k: str(v) for k, v in deja_ecrits(sortie).items() if k not in V}}
    for r in L:
        for g in "PE":
            for n, k in ((f"D1_{r['i']}_{g}", f"d1{g}" + ("" if tous else "s")), (f"D2_{r['i']}_{g}", f"d2{g}")): val[n] = "< 5 pers." if r.get("p_" + k) and np.isfinite(r[k]) else fr(r.get(k, np.nan), 0)
    if ecrire:
        s = PROJET / "99_ARCHIVES" / f"MANUSCRIT_{datetime.datetime.now():%Y-%m-%d_%Hh%M}_avant_resultats"; shutil.copytree(THESE / "manuscript", s); dst = THESE / "manuscript"; print("Sauvegarde :", s)
    else: dst = Path(dossier); dst.mkdir(parents=True, exist_ok=True)
    reste = set()
    for p in manuscrits():
        t = re.sub(r"\{\{([A-Z0-9_]+)\}\}", lambda m: val.get(m[1], m[0]), p.read_text(encoding="utf8")); reste |= set(re.findall(r"\{\{([A-Z0-9_]+)\}\}", t)); (dst / p.name).write_text(t, encoding="utf8")
    print(f"Manuscrit rempli : {dst}\nChamps encore vides : {len(reste)}"); return reste

def residus(reg, sortie):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    f, ax = plt.subplots(1, 2, figsize=(10, 4))
    for x, (k, t) in zip(ax, (("O", "Score officiel"), ("Q", "Score quotidien"))):
        m = reg[k]["res"]; x.scatter(m.fittedvalues, m.resid, s=12, color="#4a6fa5", alpha=.6); x.axhline(0, color="grey", lw=1); l = sm.nonparametric.lowess(m.resid, m.fittedvalues); x.plot(l[:, 0], l[:, 1], color="#b3402e", lw=1.5); x.set(title=t, xlabel="Valeur prévue", ylabel="Résidu")
    f.tight_layout(); f.savefig(Path(sortie).with_name("Residus_H2.png"), dpi=150); plt.close(f)

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("action", choices=("calculer", "inserer")); a.add_argument("--saisie", default=DONNEES / "Saisie_D2.xlsx"); a.add_argument("--sortie", default=SORTIE)
    a.add_argument("--dossier", default=THESE / "data_private" / "manuscrit_rempli"); a.add_argument("--ecrire", action="store_true"); a.add_argument("--d1-complet", action="store_true", help="garder les 51 profils D1 très semblables, si l'auteur a confirmé leur origine"); o = a.parse_args(); warnings.filterwarnings("ignore")
    if o.ecrire and Path(o.saisie).resolve() != (DONNEES / "Saisie_D2.xlsx").resolve(): sys.exit("--ecrire n'accepte que Présentation-Data/Saisie_D2.xlsx.")
    journal = []; V, bloque, R = calculer(o.saisie, journal); d1, brut = lire_d1(); L = rapprocher(d1, R and R["D"])
    journal += [("D1", "Lignes du fichier", brut), ("D1", "Lignes qui répètent un profil (écartées)", brut - len(d1)), ("D1", "Profils retenus", len(d1)), ("D1", "Dont profils très semblables, dans trois services", int(d1.bloc.sum()))]
    if o.action == "calculer":
        if R and all(R["reg"].values()): residus(R["reg"], o.sortie)
        c, m, e = classeur(V, L, journal, o.sortie, d1); print(f"{o.sortie}\nFiches D2 valides : {V['ENQ_N'] if V else 0} | champs calculés : {c} | à écrire : {m} | déjà écrits : {e}")
    else: inserer(o.sortie, V, L, bloque, o.ecrire, o.dossier, o.d1_complet)
    if bloque: print("À régler avant d'écrire dans la thèse :\n  " + "\n  ".join(bloque))
    doute = [f"{f} : {c}, {n}" for f, c, n in journal if n and ("trois quarts" in c or "ressemblent" in c)]
    if doute: print("À vérifier avec les fiches papier :\n  " + "\n  ".join(doute))
if __name__ == "__main__": main()
