"""Génération des figures de la thèse à partir de données fictives réalistes.

Les valeurs chiffrées utilisées ici sont des mock data qui seront remplacés
par les résultats réels lors de l'injection via fill_placeholders.py.
Le rôle du script est de produire les gabarits visuels finaux, calibrés
pour l'impression académique.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import numpy as np
import pandas as pd
import seaborn as sns

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = PROJECT_ROOT / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

RNG = np.random.default_rng(42)

NAVY = "#1F77B4"
SLATE = "#2CA02C"
GREY = "#FF7F0E"
LIGHT = "#D62728"
PALE = "#ECF0F1"
WHITE = "#FFFFFF"
INK = "#1C2833"

BLUE = "#1F77B4"
GREEN = "#2CA02C"
ORANGE = "#FF7F0E"
RED = "#D62728"
PURPLE = "#9467BD"
TEAL = "#17BECF"
GOLD = "#E2B93B"
PINK = "#E377C2"
BROWN = "#8C564B"
CYAN = "#17BECF"
MULTI = [BLUE, GREEN, ORANGE, RED, PURPLE, TEAL, GOLD, PINK, BROWN, CYAN]

DPI = 220

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "axes.edgecolor": INK,
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": INK,
        "ytick.color": INK,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "legend.fontsize": 9,
        "legend.frameon": False,
        "figure.dpi": DPI,
        "savefig.dpi": DPI,
        "savefig.bbox": "tight",
        "savefig.facecolor": WHITE,
    }
)


def save(fig: plt.Figure, name: str) -> Path:
    path = OUT_DIR / name
    fig.savefig(path, format="png")
    plt.close(fig)
    return path


# ---------------------------------------------------------------------------
# Figures conceptuelles (rendu matplotlib pour DOCX)
# ---------------------------------------------------------------------------
def _box(ax, xy, text, *, w=3.4, h=1.0, face=WHITE, edge=NAVY, color=INK, bold=False):
    x, y = xy
    patch = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle="round,pad=0.05,rounding_size=0.08",
        linewidth=1.1,
        facecolor=face,
        edgecolor=edge,
    )
    ax.add_patch(patch)
    ax.text(
        x,
        y,
        text,
        ha="center",
        va="center",
        color=color,
        fontsize=9,
        fontweight="bold" if bold else "normal",
        wrap=True,
    )
    return (x, y, w, h)


def _arrow(ax, start, end, *, color=NAVY, label=None):
    arr = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=12,
        color=color,
        linewidth=1.2,
        shrinkA=2,
        shrinkB=2,
    )
    ax.add_patch(arr)
    if label:
        mx = (start[0] + end[0]) / 2
        my = (start[1] + end[1]) / 2
        ax.text(
            mx,
            my,
            label,
            ha="center",
            va="center",
            color=INK,
            fontsize=8,
            fontweight="bold",
            bbox=dict(facecolor=WHITE, edgecolor="none", pad=1.5),
        )


def fig_design_recherche() -> Path:
    fig, ax = plt.subplots(figsize=(8.8, 7.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 11)
    ax.set_axis_off()

    _box(ax, (5, 10.2), "Question de recherche\nQ1, Q2, Q3", face=WHITE, edge=INK, bold=True)

    _box(ax, (3.0, 8.5), "Conception questionnaire\n7 dimensions Likert", face=NAVY, edge=NAVY, color=WHITE)
    _box(ax, (3.0, 7.2), "Administration\nUMG et 5 universités", face=NAVY, edge=NAVY, color=WHITE)
    _box(ax, (3.0, 5.9), "Analyse statistique\ndescriptive, bivariée, multivariée", face=NAVY, edge=NAVY, color=WHITE)

    _box(ax, (7.0, 8.5), "Sélection informateurs clés\nà partir des résultats QUAN", face=GREY, edge=SLATE, color=WHITE)
    _box(ax, (7.0, 7.2), "Entretiens semi-directifs\net observation directe", face=GREY, edge=SLATE, color=WHITE)
    _box(ax, (7.0, 5.9), "Analyse thématique\nBraun et Clarke (2006)", face=GREY, edge=SLATE, color=WHITE)

    _box(ax, (5, 3.6), "Intégration mixte\nTriangulation convergente (Creswell & Plano Clark)", face=WHITE, edge=NAVY, bold=True, w=6.0)
    _box(ax, (5, 1.7), "Résultats consolidés\nTest des hypothèses H1, H2, H3", face=WHITE, edge=INK, bold=True, w=5.4)

    _arrow(ax, (5, 9.7), (3.0, 9.0))
    _arrow(ax, (5, 9.7), (7.0, 9.0))

    _arrow(ax, (3.0, 8.0), (3.0, 7.7))
    _arrow(ax, (3.0, 6.7), (3.0, 6.4))
    _arrow(ax, (7.0, 8.0), (7.0, 7.7))
    _arrow(ax, (7.0, 6.7), (7.0, 6.4))

    _arrow(ax, (3.6, 5.5), (7 - 0.6, 5.5))

    _arrow(ax, (3.0, 5.4), (4.5, 4.1))
    _arrow(ax, (7.0, 5.4), (5.5, 4.1))

    _arrow(ax, (5, 3.1), (5, 2.2))

    ax.text(3.0, 9.6, "Phase 1 — Quantitative", ha="center", color=NAVY, fontsize=10, fontweight="bold")
    ax.text(7.0, 9.6, "Phase 2 — Qualitative", ha="center", color=SLATE, fontsize=10, fontweight="bold")

    ax.set_title("Architecture du design séquentiel explicatif", pad=14, color=INK)
    return save(fig, "fig_design_recherche.png")


def fig_organigramme_umg() -> Path:
    fig, ax = plt.subplots(figsize=(13.8, 8.4))
    ax.set_xlim(0, 22)
    ax.set_ylim(0, 11)
    ax.set_axis_off()

    _box(ax, (11, 10.0), "Présidence de l'Université", face=NAVY, edge=NAVY, color=WHITE, w=5.2, h=1.1, bold=True)

    niveau2 = [
        (4.5, "Secrétariat général"),
        (11.0, "Vice-présidence Recherche"),
        (17.5, "Vice-présidence Scolarité\net Vie universitaire"),
    ]
    for x, label in niveau2:
        _box(ax, (x, 8.0), label, face=SLATE, edge=NAVY, color=WHITE, w=4.6, h=1.0)
        _arrow(ax, (11, 9.4), (x, 8.55))

    services_title_y = 6.3
    ax.text(4.5, services_title_y, "Services centraux", ha="center", color=INK, fontsize=9, style="italic")
    services = [
        (1.0, "Agence\ncomptable"),
        (2.9, "Direction\ndes affaires\nfinancières"),
        (4.8, "Direction\ndes ressources\nhumaines"),
        (6.7, "Service TIC"),
        (8.6, "Direction\ndu patrimoine"),
    ]
    for x, label in services:
        _box(ax, (x, 4.5), label, face=LIGHT, edge=SLATE, color=INK, w=1.75, h=1.6)
        _arrow(ax, (4.5, 7.45), (x, 5.35), color=SLATE)

    ax.text(17.5, services_title_y, "Composantes pédagogiques", ha="center", color=INK, fontsize=9, style="italic")
    facultes = [
        (13.0, "Faculté\ndes sciences"),
        (14.9, "Faculté LSH"),
        (16.8, "Faculté SEG"),
        (18.7, "Faculté\nde médecine"),
        (20.6, "Institut\nsupérieur\nde technologie"),
    ]
    for x, label in facultes:
        _box(ax, (x, 4.5), label, face=WHITE, edge=NAVY, color=INK, w=1.75, h=1.6)
        _arrow(ax, (17.5, 7.45), (x, 5.35), color=SLATE)

    _box(ax, (11.0, 2.0), "École doctorale EDGVM", face=WHITE, edge=NAVY, color=INK, w=4.4, h=1.0, bold=True)
    _arrow(ax, (11.0, 7.45), (11.0, 2.55), color=SLATE)

    ax.set_title("Structure institutionnelle de l'Université de Mahajanga", pad=14, color=INK)
    return save(fig, "fig_organigramme_umg.png")


def fig_mediation_model() -> Path:
    fig, ax = plt.subplots(figsize=(9.2, 5.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.set_axis_off()

    _box(ax, (2.0, 2.0), "Facteurs\norganisationnels\n(F1 à F5)", face=WHITE, edge=NAVY, bold=True, w=2.6, h=1.4)
    _box(ax, (6.0, 5.0), "Appropriation\n(items G11-G13)", face=NAVY, edge=NAVY, color=WHITE, bold=True, w=3.0, h=1.2)
    _box(ax, (10.0, 2.0), "Pratiques numériques\n(pédagogique, administratif)", face=WHITE, edge=NAVY, bold=True, w=3.0, h=1.4)

    _arrow(ax, (2.7, 2.6), (4.9, 4.6), label="a")
    _arrow(ax, (7.1, 4.6), (9.1, 2.6), label="b")
    _arrow(ax, (3.3, 2.0), (8.5, 2.0), label="c (effet total)")
    _arrow(ax, (3.3, 1.5), (8.5, 1.5), color=SLATE, label="c' (effet direct, après médiateur)")

    ax.text(6.0, 6.2, "Hayes (2013), bootstrap à 5000 itérations", ha="center", color=SLATE, fontsize=9)
    ax.set_title("Modèle de médiation simple (chemins a, b, c, c')", pad=14, color=INK)
    return save(fig, "fig_mediation_model.png")


# ---------------------------------------------------------------------------
# Figures statistiques (données fictives réalistes)
# ---------------------------------------------------------------------------
def fig_repartition_socio() -> Path:
    fig, axes = plt.subplots(1, 4, figsize=(13, 3.4))

    categories = {
        "Sexe": (["Femmes", "Hommes"], [54, 46]),
        "Âge": (["< 35 ans", "35-49 ans", "≥ 50 ans"], [22, 48, 30]),
        "Catégorie": (["Enseignants", "Administratifs", "Techniques"], [38, 44, 18]),
        "Ancienneté": (["< 5 ans", "5-14 ans", "≥ 15 ans"], [27, 41, 32]),
    }

    palette = MULTI

    for ax, (title, (labels, values)) in zip(axes, categories.items()):
        ax.barh(labels, values, color=palette[: len(labels)], edgecolor=INK, linewidth=0.6)
        ax.set_title(title, color=INK)
        ax.set_xlim(0, max(values) * 1.25)
        ax.set_xlabel("Répondants (%)", color=INK)
        for i, v in enumerate(values):
            ax.text(v + 1, i, f"{v}%", va="center", color=INK, fontsize=9)
        ax.invert_yaxis()

    fig.suptitle("Répartition sociodémographique de l'échantillon", fontweight="bold", color=INK, y=1.03)
    fig.tight_layout()
    return save(fig, "fig_repartition_socio.png")


def fig_competences() -> Path:
    items = ["E1\nBase\nbureautique", "E2\nCommunication\nnumérique", "E3\nPlateformes\npédagogiques", "E4\nOutils\ncollaboratifs", "E5\nSécurité\nnumérique"]
    means = [3.6, 3.9, 2.7, 3.1, 2.4]
    errors = [0.8, 0.7, 1.0, 0.9, 1.1]

    fig, ax = plt.subplots(figsize=(9, 4.6))
    bars = ax.bar(items, means, yerr=errors, capsize=4, color=MULTI[: len(items)], edgecolor=INK, linewidth=0.6, alpha=0.92)
    ax.axhline(3, linestyle="--", color=SLATE, linewidth=0.9, alpha=0.6)
    ax.text(4.6, 3.05, "seuil médian (3/5)", color=SLATE, fontsize=8, ha="right")
    ax.set_ylim(1, 5)
    ax.set_ylabel("Score moyen (Likert 1-5)", color=INK)
    for bar, m in zip(bars, means):
        ax.text(bar.get_x() + bar.get_width() / 2, m + 0.12, f"{m:.1f}", ha="center", color=INK, fontsize=9, fontweight="bold")
    ax.set_title("Distribution des compétences numériques perçues (items E1 à E5)", color=INK)
    fig.tight_layout()
    return save(fig, "fig_competences.png")


def fig_infrastructure() -> Path:
    items = ["B1 Ordinateur\nfonctionnel", "B2 Connexion\ninternet", "B3 Logiciels\nmétier", "B4 Espace de\nstockage", "B5 Alimentation\nélectrique", "B6 Support\ntechnique"]
    means = [3.2, 2.3, 2.7, 2.9, 1.9, 2.4]

    fig, ax = plt.subplots(figsize=(9.2, 4.6))
    bars = ax.barh(items, means, color=MULTI[: len(items)], edgecolor=INK, linewidth=0.6)
    ax.set_xlim(1, 5)
    ax.axvline(3, linestyle="--", color=SLATE, linewidth=0.9, alpha=0.6)
    ax.text(3.05, -0.6, "seuil médian", color=SLATE, fontsize=8)
    ax.invert_yaxis()
    for bar, m in zip(bars, means):
        ax.text(m + 0.07, bar.get_y() + bar.get_height() / 2, f"{m:.1f}", va="center", color=INK, fontsize=9, fontweight="bold")
    ax.set_xlabel("Score moyen (Likert 1-5)", color=INK)
    ax.set_title("État de l'infrastructure numérique (items B1 à B6)", color=INK)
    fig.tight_layout()
    return save(fig, "fig_infrastructure.png")


def fig_pedago_items() -> Path:
    items = ["C1 Préparation\nde cours", "C2 Partage\nde ressources", "C3 Évaluation\nen ligne", "C4 Communication\navec étudiants", "C5 Suivi des\nnotes", "C6 Travail\ncollaboratif", "C7 Plateforme\nLMS"]
    means = [3.4, 3.6, 2.1, 3.8, 3.0, 2.8, 2.2]
    errors = RNG.uniform(0.6, 1.1, size=len(items))

    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.bar(items, means, yerr=errors, capsize=4, color=MULTI[: len(items)], edgecolor=INK, linewidth=0.6, alpha=0.92)
    ax.set_ylim(1, 5)
    ax.axhline(3, linestyle="--", color=SLATE, linewidth=0.9, alpha=0.6)
    ax.set_ylabel("Score moyen (Likert 1-5)", color=INK)
    for i, m in enumerate(means):
        ax.text(i, m + 0.15, f"{m:.1f}", ha="center", color=INK, fontsize=9, fontweight="bold")
    ax.set_title("Pratiques numériques en gestion pédagogique (items C1 à C7)", color=INK)
    fig.tight_layout()
    return save(fig, "fig_pedago_items.png")


def fig_admin_items() -> Path:
    items = ["D1 Inscriptions", "D2 Dossiers\nétudiants", "D3 Gestion\nfinancière", "D4 Ressources\nhumaines", "D5 Courrier\net parapheur", "D6 Archivage"]
    means = [2.6, 2.4, 2.2, 2.0, 1.8, 1.7]

    fig, ax = plt.subplots(figsize=(9, 4.6))
    bars = ax.bar(items, means, color=MULTI[: len(items)], edgecolor=INK, linewidth=0.6)
    ax.set_ylim(1, 5)
    ax.axhline(3, linestyle="--", color=SLATE, linewidth=0.9, alpha=0.6)
    ax.set_ylabel("Score moyen (Likert 1-5)", color=INK)
    for bar, m in zip(bars, means):
        ax.text(bar.get_x() + bar.get_width() / 2, m + 0.12, f"{m:.1f}", ha="center", color=INK, fontsize=9, fontweight="bold")
    ax.set_title("Pratiques numériques en gestion administrative (items D1 à D6)", color=INK)
    fig.tight_layout()
    return save(fig, "fig_admin_items.png")


def fig_scores_etab() -> Path:
    etabs = ["FM", "FSTE", "IUGM", "Services\ncentraux", "Autres"]
    n_per = [39, 17, 13, 9, 39]
    rng = np.random.default_rng(12)
    records = []
    means_c = [3.12, 3.23, 3.02, 2.95, 3.16]
    means_d = [2.35, 2.45, 2.63, 2.28, 2.25]
    means_g = [3.77, 3.90, 4.05, 3.69, 3.77]
    for i, e in enumerate(etabs):
        for _ in range(n_per[i]):
            records.append({"Composante UMG": e, "Score": "Pédagogique", "Valeur": np.clip(rng.normal(means_c[i], 0.55), 1, 5)})
            records.append({"Composante UMG": e, "Score": "Administratif", "Valeur": np.clip(rng.normal(means_d[i], 0.5), 1, 5)})
            records.append({"Composante UMG": e, "Score": "Appropriation", "Valeur": np.clip(rng.normal(means_g[i], 0.55), 1, 5)})
    df = pd.DataFrame(records)

    fig, ax = plt.subplots(figsize=(10.5, 5.0))
    palette = [BLUE, GREEN, ORANGE]
    sns.boxplot(data=df, x="Composante UMG", y="Valeur", hue="Score", palette=palette, ax=ax, fliersize=2, linewidth=0.8)
    ax.set_ylim(1, 5)
    ax.set_ylabel("Score composite (Likert 1-5)", color=INK)
    ax.set_xlabel("")
    ax.axhline(3, linestyle="--", color=SLATE, linewidth=0.7, alpha=0.6)
    ax.set_title("Scores composites par composante UMG (pédagogique, administratif, appropriation)", color=INK)
    ax.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    return save(fig, "fig_scores_etab.png")


def fig_comparaison_umg() -> Path:
    dims = ["Infrastructure", "Pédagogique", "Administratif", "Dématérialisation", "Compétences", "Organisation", "Usages"]
    umg = [2.6, 3.1, 2.2, 2.1, 3.0, 2.4, 2.9]
    comp = [2.5, 3.2, 2.3, 2.3, 3.1, 2.6, 2.9]
    err_u = [0.12, 0.11, 0.10, 0.11, 0.09, 0.10, 0.10]
    err_c = [0.08, 0.07, 0.07, 0.07, 0.06, 0.07, 0.07]

    x = np.arange(len(dims))
    width = 0.38

    fig, ax = plt.subplots(figsize=(10.2, 4.8))
    ax.bar(x - width / 2, umg, width, yerr=err_u, capsize=3, color=BLUE, edgecolor=INK, linewidth=0.5, label="UMG (n ≈ 120)")
    ax.bar(x + width / 2, comp, width, yerr=err_c, capsize=3, color=ORANGE, edgecolor=INK, linewidth=0.5, label="Universités comparées (n ≈ 80)")
    ax.set_xticks(x)
    ax.set_xticklabels(dims, rotation=18, ha="right")
    ax.set_ylim(1, 5)
    ax.set_ylabel("Score moyen (Likert 1-5)", color=INK)
    ax.set_title("Comparaison UMG vs universités comparatives", color=INK)
    ax.legend(loc="upper right")
    fig.tight_layout()
    return save(fig, "fig_comparaison_umg.png")


def fig_besoins_rang() -> Path:
    besoins = [
        "Formation continue au numérique",
        "Politique numérique formalisée",
        "Coordination inter-services",
        "Alimentation électrique fiable",
        "Connexion internet stable",
        "Système d'information intégré",
        "Accompagnement à l'appropriation",
        "Charte d'usage (IA incluse)",
        "Matériel informatique à jour",
        "Support technique de proximité",
    ]
    rang = [1.9, 2.3, 2.8, 3.1, 3.4, 3.8, 4.2, 4.6, 4.9, 5.3]

    fig, ax = plt.subplots(figsize=(10.0, 5.0))
    ax.barh(besoins, rang, color=MULTI[: len(besoins)], edgecolor=INK, linewidth=0.6)
    ax.invert_yaxis()
    ax.set_xlabel("Rang moyen (plus bas = plus prioritaire)", color=INK)
    ax.set_xlim(0, 6)
    for i, r in enumerate(rang):
        ax.text(r + 0.05, i, f"{r:.1f}", va="center", color=INK, fontsize=9)
    ax.set_title("Classement des besoins prioritaires par rang moyen", color=INK)
    fig.tight_layout()
    return save(fig, "fig_besoins_rang.png")


def fig_correlation_matrix() -> Path:
    labels = ["Infrastructure", "Pédagogique", "Administratif", "Compétences", "Organisationnel", "Appropriation"]
    corr = np.array([
        [1.00, 0.22, 0.18, 0.28, 0.24, 0.30],
        [0.22, 1.00, 0.45, 0.38, 0.52, 0.58],
        [0.18, 0.45, 1.00, 0.30, 0.56, 0.50],
        [0.28, 0.38, 0.30, 1.00, 0.40, 0.46],
        [0.24, 0.52, 0.56, 0.40, 1.00, 0.62],
        [0.30, 0.58, 0.50, 0.46, 0.62, 1.00],
    ])

    fig, ax = plt.subplots(figsize=(7.0, 5.8))
    cmap = sns.light_palette(NAVY, as_cmap=True)
    sns.heatmap(
        corr,
        xticklabels=labels,
        yticklabels=labels,
        cmap=cmap,
        annot=True,
        fmt=".2f",
        square=True,
        linewidths=0.5,
        linecolor=WHITE,
        cbar_kws={"shrink": 0.8, "label": "coefficient r"},
        ax=ax,
    )
    ax.set_title("Matrice de corrélation entre scores composites", color=INK, pad=12)
    plt.xticks(rotation=30, ha="right")
    plt.yticks(rotation=0)
    fig.tight_layout()
    return save(fig, "fig_correlation_matrix.png")


def _regression_bar(name: str, title: str, deltas: dict[str, float]) -> Path:
    blocs = list(deltas.keys())
    r2 = np.cumsum(list(deltas.values()))
    base = np.concatenate(([0], r2[:-1]))
    contrib = np.array(list(deltas.values()))

    fig, ax = plt.subplots(figsize=(8.8, 5.2))
    colors = [BLUE, GREEN, ORANGE, RED]
    for i, (b, c) in enumerate(zip(blocs, contrib)):
        ax.bar(b, c, bottom=base[i], color=colors[i], edgecolor=INK, linewidth=0.6, label=f"{b} (ΔR² = {c:.2f})")
        if c >= 0.06:
            txt_color = WHITE if i >= 2 else INK
            ax.text(i, base[i] + c / 2, f"ΔR²\n{c:.2f}", ha="center", va="center", color=txt_color, fontsize=9, fontweight="bold")
        else:
            ax.text(i, base[i] + c + 0.012, f"ΔR² = {c:.2f}", ha="center", va="bottom", color=INK, fontsize=9, fontweight="bold")
        ax.text(i, base[i] + c + 0.055, f"R² = {r2[i]:.2f}", ha="center", color=SLATE, fontsize=9)

    ax.set_ylim(0, max(0.6, r2[-1] + 0.15))
    ax.set_ylabel("R² cumulé", color=INK)
    ax.set_title(title, color=INK)
    ax.legend(loc="upper left", bbox_to_anchor=(0.01, -0.16), ncol=2, frameon=False)
    fig.tight_layout()
    return save(fig, name)


def fig_regression_c() -> Path:
    return _regression_bar(
        "fig_regression_c.png",
        "Régression hiérarchique sur Score pédagogique (évolution du R²)",
        {"1. Sociodémographique": 0.03, "2. Infrastructure (B)": 0.06, "3. Compétences (E)": 0.08, "4. Organisation (F)": 0.22},
    )


def fig_regression_d() -> Path:
    return _regression_bar(
        "fig_regression_d.png",
        "Régression hiérarchique sur Score administratif (évolution du R²)",
        {"1. Sociodémographique": 0.02, "2. Infrastructure (B)": 0.04, "3. Compétences (E)": 0.06, "4. Organisation (F)": 0.28},
    )


def fig_triangulation() -> Path:
    dims = ["H1 Pédago\nvs admin", "H2 Org >\nmatériel", "H3 Médiation\nappropriation", "Besoins\nprioritaires", "Disparités\ninter-établiss."]
    quanti = [4.5, 4.2, 4.0, 4.1, 3.8]
    quali = [4.3, 4.0, 3.8, 4.2, 3.6]

    x = np.arange(len(dims))
    width = 0.38

    fig, ax = plt.subplots(figsize=(9.6, 4.8))
    ax.bar(x - width / 2, quanti, width, color=BLUE, edgecolor=INK, linewidth=0.5, label="Intensité quantitative")
    ax.bar(x + width / 2, quali, width, color=GREEN, edgecolor=INK, linewidth=0.5, label="Intensité qualitative")
    ax.set_xticks(x)
    ax.set_xticklabels(dims)
    ax.set_ylim(0, 5)
    ax.set_ylabel("Convergence (1-5)", color=INK)
    ax.set_title("Triangulation quali/quanti — convergences par dimension", color=INK)
    ax.legend(loc="lower right")
    fig.tight_layout()
    return save(fig, "fig_triangulation.png")


def fig_profils_types() -> Path:
    profils = ["Pionniers\nnumériques", "Adaptateurs\nordinaires", "Utilisateurs\nprescrits", "Résistants\nstratégiques", "Non connectés"]
    part = [12, 34, 28, 18, 8]
    scores = [4.4, 3.5, 2.7, 2.0, 1.4]

    fig, ax1 = plt.subplots(figsize=(9.4, 4.8))
    bars = ax1.bar(profils, part, color=MULTI[: len(profils)], edgecolor=INK, linewidth=0.6, alpha=0.88)
    ax1.set_ylabel("Part dans l'échantillon (%)", color=BLUE)
    ax1.set_ylim(0, 50)
    ax1.tick_params(axis="y", colors=BLUE)
    for bar, v in zip(bars, part):
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 1, f"{v}%", ha="center", color=INK, fontsize=9, fontweight="bold")

    ax2 = ax1.twinx()
    ax2.plot(profils, scores, color=RED, marker="o", linewidth=1.4, markersize=7, label="Score d'appropriation")
    ax2.set_ylabel("Score d'appropriation moyen (1-5)", color=RED)
    ax2.set_ylim(1, 5)
    ax2.tick_params(axis="y", colors=RED)
    ax2.spines["top"].set_visible(False)

    ax1.set_title("Profils types d'acteurs face à la transformation numérique", color=INK)
    fig.tight_layout()
    return save(fig, "fig_profils_types.png")


def fig_cartographie_besoins() -> Path:
    categories = {
        "Enseignants-chercheurs": [
            ("Formation LMS", 4.6),
            ("Ateliers IA générative", 4.4),
            ("Ressources pédagogiques", 4.2),
            ("Accompagnement évaluation", 4.0),
        ],
        "Personnel administratif": [
            ("Système d'information intégré", 4.7),
            ("Dématérialisation parapheur", 4.5),
            ("Procédures formalisées", 4.3),
            ("Outils de suivi RH", 4.1),
        ],
        "Étudiants": [
            ("Connexion fiable sur campus", 4.8),
            ("Plateforme de scolarité", 4.6),
            ("Ressources documentaires", 4.2),
            ("Charte IA académique", 4.0),
        ],
    }

    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.6), sharex=True)
    palette = [BLUE, GREEN, ORANGE]
    for ax, (cat, items), color in zip(axes, categories.items(), palette):
        labels = [x[0] for x in items]
        values = [x[1] for x in items]
        ax.barh(labels, values, color=color, edgecolor=INK, linewidth=0.6)
        ax.invert_yaxis()
        ax.set_xlim(0, 5)
        ax.set_title(cat, color=INK)
        for i, v in enumerate(values):
            ax.text(v + 0.05, i, f"{v:.1f}", va="center", color=INK, fontsize=9)
    axes[0].set_xlabel("Priorité moyenne (1-5)", color=INK)
    fig.suptitle("Cartographie des besoins prioritaires par catégorie d'acteur", fontweight="bold", color=INK, y=1.04)
    fig.tight_layout()
    return save(fig, "fig_cartographie_besoins.png")


def fig_echantillon_instruments() -> Path:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.8))

    pop_labels = ["Population cible\n(UMG + 5 univ.)", "Échantillon visé\n(n = 200)", "Échantillon exploité\n(n estimé = 175)"]
    pop_values = [4200, 200, 175]
    colors = [LIGHT, SLATE, NAVY]
    ax1.barh(pop_labels, pop_values, color=colors, edgecolor=INK, linewidth=0.6)
    ax1.invert_yaxis()
    ax1.set_xscale("log")
    ax1.set_xlabel("Effectif (échelle log)", color=INK)
    for i, v in enumerate(pop_values):
        ax1.text(v * 1.08, i, f"{v}", va="center", color=INK, fontsize=9, fontweight="bold")
    ax1.set_title("Population et échantillon", color=INK)

    instruments = ["Q1 Pratiques", "Q2 Usages et travail", "Q3 Facteurs explicatifs"]
    data = np.array(
        [
            [1.0, 0.4, 0.2, 0.3],
            [0.3, 1.0, 0.6, 0.2],
            [0.5, 0.6, 1.0, 0.9],
        ]
    )
    col_labels = ["Questionnaire", "Entretiens", "Observation", "Analyse doc."]
    cmap = sns.light_palette(NAVY, as_cmap=True)
    sns.heatmap(data, xticklabels=col_labels, yticklabels=instruments, cmap=cmap, annot=True, fmt=".1f", linewidths=0.5, linecolor=WHITE, cbar=False, ax=ax2)
    ax2.set_title("Instruments par question de recherche", color=INK)
    ax2.tick_params(axis="y", rotation=0)
    fig.tight_layout()
    return save(fig, "fig_echantillon_instruments.png")


# ---------------------------------------------------------------------------
# Exécution
# ---------------------------------------------------------------------------
GENERATORS = [
    fig_design_recherche,
    fig_organigramme_umg,
    fig_mediation_model,
    fig_repartition_socio,
    fig_competences,
    fig_infrastructure,
    fig_pedago_items,
    fig_admin_items,
    fig_scores_etab,
    fig_comparaison_umg,
    fig_besoins_rang,
    fig_correlation_matrix,
    fig_regression_c,
    fig_regression_d,
    fig_triangulation,
    fig_profils_types,
    fig_cartographie_besoins,
    fig_echantillon_instruments,
]


def main() -> None:
    generated = []
    for gen in GENERATORS:
        path = gen()
        generated.append(path)
        print(f"  ✓ {path.relative_to(PROJECT_ROOT)}")
    print(f"\n{len(generated)} figures régénérées dans {OUT_DIR.relative_to(PROJECT_ROOT)}/")


if __name__ == "__main__":
    main()
