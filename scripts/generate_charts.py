#!/usr/bin/env python3
"""Génère les figures de la thèse.

Les figures conceptuelles restent indépendantes des données. Les figures
statistiques lisent les valeurs dans un fichier YAML de résultats, afin que
les tableaux et les graphiques proviennent de la même source. Le mode
``neutral`` produit des figures d'attente pour le manuscrit source.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

try:
    import yaml
except ImportError:
    print("Erreur : PyYAML requis. Installer avec : pip install pyyaml")
    sys.exit(1)


PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = PROJECT_ROOT / "figures"
DATA: dict[str, object] = {}
MODE = "data"

NAVY = "#1F77B4"
GREEN = "#2CA02C"
ORANGE = "#FF7F0E"
RED = "#D62728"
PURPLE = "#9467BD"
TEAL = "#17BECF"
GOLD = "#E2B93B"
PINK = "#E377C2"
BROWN = "#8C564B"
CYAN = "#17BECF"
LIGHT = "#D62728"
WHITE = "#FFFFFF"
INK = "#1C2833"
PALE = "#ECF0F1"
MULTI = [NAVY, GREEN, ORANGE, RED, PURPLE, TEAL, GOLD, PINK, BROWN, CYAN]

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
        "figure.dpi": 220,
        "savefig.dpi": 220,
        "savefig.bbox": "tight",
        "savefig.facecolor": WHITE,
    }
)


def load_values(path: Path | None) -> dict[str, object]:
    if path is None:
        return {}
    if not path.exists():
        raise FileNotFoundError(f"Fichier YAML introuvable : {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError(f"Le YAML doit contenir un dictionnaire : {path}")
    return data


def as_float(raw: object, default: float = np.nan) -> float:
    if raw is None:
        return default
    if isinstance(raw, (int, float, np.integer, np.floating)):
        return float(raw)
    text = str(raw).strip().replace("\xa0", " ").replace("%", "")
    text = text.replace(",", ".")
    match = re.search(r"-?\d+(?:\.\d+)?", text)
    if not match:
        return default
    return float(match.group(0))


def val(key: str, default: float = np.nan) -> float:
    return as_float(DATA.get(key), default)


def txt(key: str, default: str = "") -> str:
    raw = DATA.get(key, default)
    return str(raw).strip() if raw is not None else default


def fr_num(value: float, digits: int = 1) -> str:
    if np.isnan(value):
        return ""
    return f"{value:.{digits}f}".replace(".", ",")


def save(fig: plt.Figure, name: str) -> Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / name
    fig.savefig(path, format="png")
    plt.close(fig)
    return path


def neutral_figure(name: str, title: str) -> Path:
    fig, ax = plt.subplots(figsize=(9.2, 4.8))
    ax.set_axis_off()
    panel = FancyBboxPatch(
        (0.08, 0.22),
        0.84,
        0.48,
        boxstyle="round,pad=0.02,rounding_size=0.03",
        linewidth=1.2,
        edgecolor=NAVY,
        facecolor=PALE,
        transform=ax.transAxes,
    )
    ax.add_patch(panel)
    ax.text(0.5, 0.58, title, ha="center", va="center", color=INK, fontsize=13, fontweight="bold", transform=ax.transAxes)
    ax.text(
        0.5,
        0.40,
        "Figure statistique à générer après injection des données d'enquête",
        ha="center",
        va="center",
        color=INK,
        fontsize=11,
        transform=ax.transAxes,
    )
    ax.text(
        0.5,
        0.30,
        "Le manuscrit source conserve les variables ; la version provisoire utilise le YAML mock.",
        ha="center",
        va="center",
        color=INK,
        fontsize=9,
        transform=ax.transAxes,
    )
    return save(fig, name)


def maybe_neutral(name: str, title: str) -> Path | None:
    if MODE == "neutral":
        return neutral_figure(name, title)
    return None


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
    ax.text(x, y, text, ha="center", va="center", color=color, fontsize=9, fontweight="bold" if bold else "normal", wrap=True)


def _arrow(ax, start, end, *, color=NAVY, label=None):
    arr = FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=12, color=color, linewidth=1.2, shrinkA=2, shrinkB=2)
    ax.add_patch(arr)
    if label:
        mx = (start[0] + end[0]) / 2
        my = (start[1] + end[1]) / 2
        ax.text(mx, my, label, ha="center", va="center", color=INK, fontsize=8, fontweight="bold", bbox=dict(facecolor=WHITE, edgecolor="none", pad=1.5))


def fig_design_recherche() -> Path:
    fig, ax = plt.subplots(figsize=(8.8, 7.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 11)
    ax.set_axis_off()
    _box(ax, (5, 10.2), "Question de recherche\nQ1, Q2, Q3", face=WHITE, edge=INK, bold=True)
    _box(ax, (3.0, 8.5), "Conception questionnaire\n7 dimensions Likert", face=NAVY, edge=NAVY, color=WHITE)
    _box(ax, (3.0, 7.2), "Administration\nUMG et 5 universités", face=NAVY, edge=NAVY, color=WHITE)
    _box(ax, (3.0, 5.9), "Analyse statistique\ndescriptive, bivariée, multivariée", face=NAVY, edge=NAVY, color=WHITE)
    _box(ax, (7.0, 8.5), "Sélection informateurs clés\nà partir des résultats QUAN", face=ORANGE, edge=GREEN, color=WHITE)
    _box(ax, (7.0, 7.2), "Entretiens semi-directifs\net observation directe", face=ORANGE, edge=GREEN, color=WHITE)
    _box(ax, (7.0, 5.9), "Analyse thématique\nBraun et Clarke (2006)", face=ORANGE, edge=GREEN, color=WHITE)
    _box(ax, (5, 3.6), "Intégration mixte\nTriangulation convergente (Creswell & Plano Clark)", face=WHITE, edge=NAVY, bold=True, w=6.0)
    _box(ax, (5, 1.7), "Résultats consolidés\nTest des hypothèses H1, H2, H3", face=WHITE, edge=INK, bold=True, w=5.4)
    _arrow(ax, (5, 9.7), (3.0, 9.0))
    _arrow(ax, (5, 9.7), (7.0, 9.0))
    _arrow(ax, (3.0, 8.0), (3.0, 7.7))
    _arrow(ax, (3.0, 6.7), (3.0, 6.4))
    _arrow(ax, (7.0, 8.0), (7.0, 7.7))
    _arrow(ax, (7.0, 6.7), (7.0, 6.4))
    _arrow(ax, (3.6, 5.5), (6.4, 5.5))
    _arrow(ax, (3.0, 5.4), (4.5, 4.1))
    _arrow(ax, (7.0, 5.4), (5.5, 4.1))
    _arrow(ax, (5, 3.1), (5, 2.2))
    ax.text(3.0, 9.6, "Phase 1 - Quantitative", ha="center", color=NAVY, fontsize=10, fontweight="bold")
    ax.text(7.0, 9.6, "Phase 2 - Qualitative", ha="center", color=GREEN, fontsize=10, fontweight="bold")
    ax.set_title("Architecture du design séquentiel explicatif", pad=14, color=INK)
    return save(fig, "fig_design_recherche.png")


def fig_organigramme_umg() -> Path:
    fig, ax = plt.subplots(figsize=(14.6, 9.6))
    ax.set_xlim(0, 24)
    ax.set_ylim(-0.4, 13)
    ax.set_axis_off()

    def panel(x, y, w, h, title, lines, color):
        patch = FancyBboxPatch(
            (x - w / 2, y - h / 2),
            w,
            h,
            boxstyle="round,pad=0.08,rounding_size=0.12",
            linewidth=1.25,
            facecolor=WHITE,
            edgecolor=color,
        )
        ax.add_patch(patch)
        ax.text(x, y + h / 2 - 0.38, title, ha="center", va="center", color=color, fontsize=10, fontweight="bold")
        ax.plot([x - w / 2 + 0.25, x + w / 2 - 0.25], [y + h / 2 - 0.75, y + h / 2 - 0.75], color=color, linewidth=0.8)
        ax.text(x, y - 0.18, "\n".join(lines), ha="center", va="center", color=INK, fontsize=8.7, linespacing=1.25)

    umg_xy = (12, 11.55)
    _box(
        ax,
        umg_xy,
        "Université de Mahajanga\nUMG",
        face=NAVY,
        edge=NAVY,
        color=WHITE,
        w=4.4,
        h=1.45,
        bold=True,
    )
    ax.text(
        12,
        10.55,
        "terrain principal de l'enquête",
        ha="center",
        va="center",
        color=INK,
        fontsize=8.7,
        style="italic",
    )

    panels = [
        ((5.1, 8.75), 7.2, 2.4, "Gouvernance et services centraux", [
            "Présidence, vice-présidences",
            "Scolarité centrale, DAAF, patrimoine",
            "DTIC, office du baccalauréat, services d'appui",
        ], NAVY, "campus"),
        ((18.9, 8.75), 7.2, 2.4, "Facultés", [
            "Faculté de Médecine (FM)",
            "Faculté des Sciences, Technologies",
            "et de l'Environnement (FSTE)",
        ], GREEN, "campus"),
        ((5.1, 5.35), 7.2, 3.3, "Instituts", [
            "IOSTM - odontostomatologie",
            "IUGM - gestion et management",
            "ISSTM - sciences et technologie",
            "IUTAM - technologie et agronomie",
            "ILCSS - lettres et sciences sociales",
        ], ORANGE, "campus"),
        ((18.9, 5.35), 7.2, 3.3, "Écoles et formations rattachées", [
            "EDSP, ET, ELCI",
            "EV, EP, ENS",
            "EATP, UFRSS",
        ], PURPLE, "campus"),
        ((6.3, 2.15), 8.6, 2.5, "Recherche doctorale et appui scientifique", [
            "EDGVM - Génie du Vivant et Modélisation",
            "EDEN - Écosystèmes Naturels",
            "EDNES - Nutrition, Environnement, Santé",
            "Musée régional Akiba",
        ], TEAL, "campus"),
        ((17.7, 2.15), 8.6, 2.5, "Annexes régionales (hors campus)", [
            "Sofia, district d'Antsohihy :",
            "IUGM, EDSP, IUTAM",
            "Betsiboka, district de Maevatanana : IUGM",
        ], GOLD, "regional"),
    ]
    # Tracer d'abord les lignes de rattachement, pour qu'elles passent sous les boîtes
    for (xy, w, h, title, lines, color, kind) in panels:
        x_target, y_target = xy
        linestyle = "-" if kind == "campus" else (0, (4, 2))
        ax.plot(
            [umg_xy[0], x_target],
            [umg_xy[1] - 0.7, y_target + h / 2],
            color=color,
            linewidth=0.9,
            linestyle=linestyle,
            alpha=0.55,
            zorder=1,
        )
    for (xy, w, h, title, lines, color, kind) in panels:
        panel(*xy, w, h, title, lines, color)

    ax.text(
        12,
        0.35,
        "Lecture : l'UMG articule six catégories de composantes pédagogiques, administratives et scientifiques sur ses campus mahajangais",
        ha="center",
        va="center",
        color=INK,
        fontsize=8.5,
    )
    ax.text(
        12,
        -0.05,
        "(Mahajanga Be, Ambondrona) et dans deux implantations régionales (Sofia/Antsohihy, Betsiboka/Maevatanana), d'où l'enjeu de coordination numérique.",
        ha="center",
        va="center",
        color=INK,
        fontsize=8.5,
    )
    ax.set_title("Cartographie des composantes de l'Université de Mahajanga", pad=14, color=INK)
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
    _arrow(ax, (3.3, 2.0), (8.5, 2.0), label="c")
    _arrow(ax, (3.3, 1.5), (8.5, 1.5), color=GREEN, label="c'")
    ax.text(6.0, 6.2, "Hayes (2013), bootstrap à 5000 itérations", ha="center", color=GREEN, fontsize=9)
    ax.set_title("Modèle de médiation simple (chemins a, b, c, c')", pad=14, color=INK)
    return save(fig, "fig_mediation_model.png")


def fig_echantillon_instruments() -> Path:
    placeholder = maybe_neutral("fig_echantillon_instruments.png", "Population, échantillon et instruments")
    if placeholder:
        return placeholder
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.8))
    pop_labels = ["Questionnaires totaux", "UMG", "Universités comparées", "Questionnaires exploitables"]
    pop_values = [val("N_TOTAL", 0), val("N_UMG", 0), val("N_COMP", 0), val("N_VALIDE", 0)]
    colors = [LIGHT, NAVY, ORANGE, GREEN]
    ax1.barh(pop_labels, pop_values, color=colors, edgecolor=INK, linewidth=0.6)
    ax1.invert_yaxis()
    ax1.set_xlabel("Effectif", color=INK)
    for i, v in enumerate(pop_values):
        ax1.text(v + max(pop_values) * 0.02, i, fr_num(v, 0), va="center", color=INK, fontsize=9, fontweight="bold")
    ax1.set_title("Population et échantillon", color=INK)
    instruments = ["Q1 Pratiques", "Q2 Usages et travail", "Q3 Facteurs explicatifs"]
    matrix = np.array([[1.0, 0.4, 0.2, 0.3], [0.3, 1.0, 0.6, 0.2], [0.5, 0.6, 1.0, 0.9]])
    col_labels = ["Questionnaire", "Entretiens", "Observation", "Analyse doc."]
    sns.heatmap(matrix, xticklabels=col_labels, yticklabels=instruments, cmap=sns.light_palette(NAVY, as_cmap=True), annot=True, fmt=".1f", linewidths=0.5, linecolor=WHITE, cbar=False, ax=ax2)
    ax2.set_title("Instruments par question de recherche", color=INK)
    ax2.tick_params(axis="y", rotation=0)
    fig.tight_layout()
    return save(fig, "fig_echantillon_instruments.png")


def fig_repartition_socio() -> Path:
    placeholder = maybe_neutral("fig_repartition_socio.png", "Répartition sociodémographique de l'échantillon")
    if placeholder:
        return placeholder
    fig, axes = plt.subplots(1, 4, figsize=(14.2, 3.8))
    categories = {
        "Sexe": (["Femmes", "Hommes"], [val("A1_F_PCT"), val("A1_M_PCT")]),
        "Âge": (["<25", "25-29", "30-39", "40-49", "50+"], [val(f"A2_{i}_PCT") for i in range(1, 6)]),
        "Catégorie": (["Ens.", "PAT", "Resp.", "Étud.", "Autres"], [val("A3_1_PCT"), val("A3_2_PCT"), val("A3_3_PCT") + val("A3_4_PCT"), val("A3_5_PCT"), val("A3_6_PCT")]),
        "Ancienneté": (["<2", "2-5", "5-10", "11-20", "20+"], [val(f"A5_{i}_PCT") for i in range(1, 6)]),
    }
    for ax, (title, (labels, values)) in zip(axes, categories.items()):
        ax.barh(labels, values, color=MULTI[: len(labels)], edgecolor=INK, linewidth=0.6)
        ax.set_title(title, color=INK)
        ax.set_xlim(0, max(values) * 1.28 if max(values) > 0 else 100)
        ax.set_xlabel("Répondants (%)", color=INK)
        for i, v in enumerate(values):
            ax.text(v + max(values) * 0.03, i, f"{fr_num(v, 1)} %", va="center", color=INK, fontsize=8)
        ax.invert_yaxis()
    fig.suptitle("Répartition sociodémographique de l'échantillon", fontweight="bold", color=INK, y=1.04)
    fig.tight_layout()
    return save(fig, "fig_repartition_socio.png")


def fig_competences() -> Path:
    placeholder = maybe_neutral("fig_competences.png", "Distribution des compétences numériques perçues")
    if placeholder:
        return placeholder
    items = ["E1\nBureautique", "E2\nFormation", "E3\nRésolution\ntechnique", "E4\nPlateformes", "E5\nNouveaux\noutils"]
    means = [val(f"E{i}_MOY") for i in range(1, 6)]
    errors = [val(f"E{i}_ET", 0) for i in range(1, 6)]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    bars = ax.bar(items, means, yerr=errors, capsize=4, color=MULTI[: len(items)], edgecolor=INK, linewidth=0.6, alpha=0.92)
    ax.axhline(3, linestyle="--", color=GREEN, linewidth=0.9, alpha=0.6)
    ax.text(len(items) - 0.35, 3.05, "seuil médian (3/5)", color=GREEN, fontsize=8, ha="right")
    ax.set_ylim(1, 5)
    ax.set_ylabel("Score moyen (Likert 1-5)", color=INK)
    for bar, m in zip(bars, means):
        ax.text(bar.get_x() + bar.get_width() / 2, m + 0.12, fr_num(m, 2), ha="center", color=INK, fontsize=9, fontweight="bold")
    ax.set_title("Distribution des compétences numériques perçues (items E1 à E5)", color=INK)
    fig.tight_layout()
    return save(fig, "fig_competences.png")


def fig_infrastructure() -> Path:
    placeholder = maybe_neutral("fig_infrastructure.png", "État de l'infrastructure numérique")
    if placeholder:
        return placeholder
    items = ["B1 Ordinateur\nfonctionnel", "B2 Connexion\ninternet", "B3 Logiciels", "B4 Support\ntechnique", "B5 Électricité", "B6 Équipements\nsalles"]
    means = [val(f"B{i}_MOY") for i in range(1, 7)]
    fig, ax = plt.subplots(figsize=(9.2, 4.6))
    bars = ax.barh(items, means, color=MULTI[: len(items)], edgecolor=INK, linewidth=0.6)
    ax.set_xlim(1, 5)
    ax.axvline(3, linestyle="--", color=GREEN, linewidth=0.9, alpha=0.6)
    ax.text(3.05, -0.6, "seuil médian", color=GREEN, fontsize=8)
    ax.invert_yaxis()
    for bar, m in zip(bars, means):
        ax.text(m + 0.07, bar.get_y() + bar.get_height() / 2, fr_num(m, 2), va="center", color=INK, fontsize=9, fontweight="bold")
    ax.set_xlabel("Score moyen (Likert 1-5)", color=INK)
    ax.set_title("État de l'infrastructure numérique (items B1 à B6)", color=INK)
    fig.tight_layout()
    return save(fig, "fig_infrastructure.png")


def fig_pedago_items() -> Path:
    placeholder = maybe_neutral("fig_pedago_items.png", "Pratiques numériques en gestion pédagogique")
    if placeholder:
        return placeholder
    items = ["C1\nInscriptions", "C2\nNotes", "C3\nEmplois\ndu temps", "C4\nSuivi\nparcours", "C5\nPlateformes", "C6\nSupports", "C7\nPV"]
    means = [val(f"C{i}_MOY") for i in range(1, 8)]
    errors = [val(f"C{i}_ET", 0) for i in range(1, 8)]
    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.bar(items, means, yerr=errors, capsize=4, color=MULTI[: len(items)], edgecolor=INK, linewidth=0.6, alpha=0.92)
    ax.set_ylim(1, 5)
    ax.axhline(3, linestyle="--", color=GREEN, linewidth=0.9, alpha=0.6)
    ax.set_ylabel("Score moyen (Likert 1-5)", color=INK)
    for i, m in enumerate(means):
        ax.text(i, m + 0.15, fr_num(m, 2), ha="center", color=INK, fontsize=9, fontweight="bold")
    ax.set_title("Pratiques numériques en gestion pédagogique (items C1 à C7)", color=INK)
    fig.tight_layout()
    return save(fig, "fig_pedago_items.png")


def fig_admin_items() -> Path:
    placeholder = maybe_neutral("fig_admin_items.png", "Pratiques numériques en gestion administrative")
    if placeholder:
        return placeholder
    items = ["D1\nProcédures", "D2\nGRH", "D3\nBudget", "D4\nCourriers", "D5\nArchives", "D6\nTraçabilité"]
    means = [val(f"D{i}_MOY") for i in range(1, 7)]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    bars = ax.bar(items, means, color=MULTI[: len(items)], edgecolor=INK, linewidth=0.6)
    ax.set_ylim(1, 5)
    ax.axhline(3, linestyle="--", color=GREEN, linewidth=0.9, alpha=0.6)
    ax.set_ylabel("Score moyen (Likert 1-5)", color=INK)
    for bar, m in zip(bars, means):
        ax.text(bar.get_x() + bar.get_width() / 2, m + 0.12, fr_num(m, 2), ha="center", color=INK, fontsize=9, fontweight="bold")
    ax.set_title("Pratiques numériques en gestion administrative (items D1 à D6)", color=INK)
    fig.tight_layout()
    return save(fig, "fig_admin_items.png")


def fig_scores_etab() -> Path:
    placeholder = maybe_neutral("fig_scores_etab.png", "Scores composites par composante UMG")
    if placeholder:
        return placeholder
    etabs = [("FM", "FM"), ("FSTE", "FSTE"), ("IUGM", "IUGM"), ("Services\ncentraux", "SC"), ("Autres", "AUT")]
    labels = [e[0] for e in etabs]
    keys = [e[1] for e in etabs]
    x = np.arange(len(labels))
    width = 0.25
    c_vals = [val(f"C_{k}") for k in keys]
    d_vals = [val(f"D_{k}") for k in keys]
    g_vals = [val(f"G_{k}") for k in keys]
    fig, ax = plt.subplots(figsize=(10.5, 5.0))
    ax.bar(x - width, c_vals, width, color=NAVY, edgecolor=INK, linewidth=0.5, label="Pédagogique")
    ax.bar(x, d_vals, width, color=GREEN, edgecolor=INK, linewidth=0.5, label="Administratif")
    ax.bar(x + width, g_vals, width, color=ORANGE, edgecolor=INK, linewidth=0.5, label="Appropriation")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(1, 5)
    ax.set_ylabel("Score composite (Likert 1-5)", color=INK)
    ax.axhline(3, linestyle="--", color=GREEN, linewidth=0.7, alpha=0.6)
    ax.set_title("Scores composites par composante UMG", color=INK)
    ax.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    return save(fig, "fig_scores_etab.png")


def fig_comparaison_umg() -> Path:
    placeholder = maybe_neutral("fig_comparaison_umg.png", "Comparaison UMG vs universités comparatives")
    if placeholder:
        return placeholder
    dims = [("Infrastructure", "B"), ("Pédagogique", "C"), ("Administratif", "D")]
    labels = [d[0] for d in dims]
    umg = [val(f"{key}_UMG") for _, key in dims]
    comp = [val(f"{key}_COMP") for _, key in dims]
    x = np.arange(len(dims))
    width = 0.38
    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    ax.bar(x - width / 2, umg, width, color=NAVY, edgecolor=INK, linewidth=0.5, label=f"UMG (n = {fr_num(val('N_UMG', 0), 0)})")
    ax.bar(x + width / 2, comp, width, color=ORANGE, edgecolor=INK, linewidth=0.5, label=f"Comparatives (n = {fr_num(val('N_COMP', 0), 0)})")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(1, 5)
    ax.set_ylabel("Score moyen (Likert 1-5)", color=INK)
    ax.set_title("Comparaison UMG vs universités comparatives", color=INK)
    ax.legend(loc="upper right")
    fig.tight_layout()
    return save(fig, "fig_comparaison_umg.png")


def fig_besoins_rang() -> Path:
    placeholder = maybe_neutral("fig_besoins_rang.png", "Classement des besoins prioritaires")
    if placeholder:
        return placeholder
    records = [(txt(f"H_R{i}", f"H{i}"), val(f"H_R{i}_MOY")) for i in range(1, 7)]
    labels = [r[0] for r in records]
    ranks = [r[1] for r in records]
    fig, ax = plt.subplots(figsize=(10.0, 5.0))
    ax.barh(labels, ranks, color=MULTI[: len(labels)], edgecolor=INK, linewidth=0.6)
    ax.invert_yaxis()
    ax.set_xlabel("Rang moyen (plus bas = plus prioritaire)", color=INK)
    ax.set_xlim(0, max(ranks) * 1.18 if max(ranks) > 0 else 6)
    for i, r in enumerate(ranks):
        ax.text(r + 0.05, i, fr_num(r, 2), va="center", color=INK, fontsize=9)
    ax.set_title("Classement des besoins prioritaires par rang moyen", color=INK)
    fig.tight_layout()
    return save(fig, "fig_besoins_rang.png")


def fig_correlation_matrix() -> Path:
    placeholder = maybe_neutral("fig_correlation_matrix.png", "Matrice de corrélation entre les scores composites")
    if placeholder:
        return placeholder
    letters = ["B", "C", "D", "E", "F", "G", "I"]
    labels = ["Infrastructure", "Pédagogique", "Administratif", "Compétences", "Organisationnel", "Appropriation", "Gouvernance"]
    corr = np.eye(len(letters))
    for i, a in enumerate(letters):
        for j, b in enumerate(letters):
            if i == j:
                continue
            key = f"R_{a}{b}" if f"R_{a}{b}" in DATA else f"R_{b}{a}"
            corr[i, j] = val(key)
    annot = np.vectorize(lambda x: fr_num(x, 2))(corr)
    fig, ax = plt.subplots(figsize=(7.8, 6.6))
    sns.heatmap(
        corr,
        xticklabels=labels,
        yticklabels=labels,
        cmap=sns.light_palette(NAVY, as_cmap=True),
        annot=annot,
        fmt="",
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


def _regression_bar(name: str, title: str, letter: str) -> Path:
    placeholder = maybe_neutral(name, title)
    if placeholder:
        return placeholder
    blocs = ["Contrôles", "Infrastructure", "Compétences", "Organisation"]
    deltas = np.array([val(f"DR2_{i}{letter}", 0) for i in range(1, 5)])
    r2 = np.array([val(f"R2_{i}{letter}", np.nan) for i in range(1, 5)])
    if np.isnan(r2).any():
        r2 = np.cumsum(deltas)
    base = np.concatenate(([0], r2[:-1]))
    fig, ax = plt.subplots(figsize=(8.8, 5.2))
    for i, (bloc, delta) in enumerate(zip(blocs, deltas)):
        ax.bar(bloc, delta, bottom=base[i], color=MULTI[i], edgecolor=INK, linewidth=0.6, label=f"{bloc} (ΔR² = {fr_num(delta, 3)})")
        label_y = base[i] + max(delta / 2, 0.015)
        ax.text(i, label_y, f"ΔR²\n{fr_num(delta, 3)}", ha="center", va="center", color=WHITE if i >= 2 and delta > 0.04 else INK, fontsize=9, fontweight="bold")
        ax.text(i, r2[i] + 0.025, f"R² = {fr_num(r2[i], 3)}", ha="center", color=INK, fontsize=9)
    ax.set_ylim(0, max(0.45, np.nanmax(r2) + 0.12))
    ax.set_ylabel("R² cumulé", color=INK)
    ax.set_title(title, color=INK)
    ax.legend(loc="upper left", bbox_to_anchor=(0.01, -0.16), ncol=2, frameon=False)
    fig.tight_layout()
    return save(fig, name)


def fig_regression_c() -> Path:
    return _regression_bar("fig_regression_c.png", "Régression hiérarchique sur Score pédagogique", "C")


def fig_regression_d() -> Path:
    return _regression_bar("fig_regression_d.png", "Régression hiérarchique sur Score administratif", "D")


def fig_triangulation() -> Path:
    placeholder = maybe_neutral("fig_triangulation.png", "Triangulation qualitative et quantitative")
    if placeholder:
        return placeholder
    rows = [
        ("H1", txt("QUANTI_H1"), txt("QUALI_H1"), txt("TRIANG_H1")),
        ("H2", txt("QUANTI_H2"), txt("QUALI_H2"), txt("TRIANG_H2")),
        ("H3", txt("QUANTI_H3"), txt("QUALI_H3"), txt("TRIANG_H3")),
        ("Besoins", txt("QUANTI_BES"), txt("QUALI_BES"), txt("TRIANG_BES")),
        ("Disparités", txt("QUANTI_DISP"), txt("QUALI_DISP"), txt("TRIANG_DISP")),
    ]
    fig, ax = plt.subplots(figsize=(11.5, 6.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.set_axis_off()
    headers = [("Dimension", 1.0), ("Quantitatif", 3.6), ("Qualitatif", 6.7), ("Méta-inférence", 10.0)]
    for label, x in headers:
        ax.text(x, 6.5, label, ha="center", va="center", color=WHITE, fontsize=10, fontweight="bold", bbox=dict(facecolor=NAVY, edgecolor=NAVY, boxstyle="round,pad=0.35"))
    for idx, (dim, quanti, quali, tri) in enumerate(rows):
        y = 5.6 - idx * 1.05
        ax.text(1.0, y, dim, ha="center", va="center", color=INK, fontsize=10, fontweight="bold")
        for x, text, color in [(3.6, quanti, PALE), (6.7, quali, PALE), (10.0, tri, "#F8F9F9")]:
            box = FancyBboxPatch((x - 1.35, y - 0.38), 2.7, 0.76, boxstyle="round,pad=0.03,rounding_size=0.04", linewidth=0.7, edgecolor=NAVY, facecolor=color)
            ax.add_patch(box)
            ax.text(x, y, text[:95], ha="center", va="center", color=INK, fontsize=7.5, wrap=True)
    ax.set_title("Triangulation quali/quanti par dimension d'analyse", color=INK, pad=10)
    fig.tight_layout()
    return save(fig, "fig_triangulation.png")


def fig_profils_types() -> Path:
    placeholder = maybe_neutral("fig_profils_types.png", "Profils types d'acteurs face au numérique")
    if placeholder:
        return placeholder
    profils = [
        ("Précurseurs", "Usages avancés\nformation continue"),
        ("Pragmatiques", "Usages ciblés\nappropriation sélective"),
        ("Contraints", "Usages subis\nmarge réduite"),
        ("Réticents", "Usages limités\ndéfiance installée"),
    ]
    fig, ax = plt.subplots(figsize=(9.4, 4.8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.set_axis_off()
    positions = [(2.0, 3.5), (5.0, 3.5), (2.0, 1.5), (5.0, 1.5)]
    for i, ((title, desc), pos) in enumerate(zip(profils, positions)):
        _box(ax, pos, f"{title}\n{desc}", face=MULTI[i], edge=INK, color=WHITE if i < 3 else INK, w=2.4, h=1.25, bold=True)
    ax.text(8.2, 3.5, "Axe horizontal\nmaîtrise des outils", ha="center", va="center", color=INK, fontsize=9)
    ax.text(8.2, 1.5, "Axe vertical\nmarge d'action", ha="center", va="center", color=INK, fontsize=9)
    _arrow(ax, (1.0, 0.45), (6.4, 0.45), color=NAVY)
    _arrow(ax, (0.7, 0.65), (0.7, 4.35), color=NAVY)
    ax.set_title("Profils types d'acteurs face à la transformation numérique", color=INK)
    fig.tight_layout()
    return save(fig, "fig_profils_types.png")


def fig_cartographie_besoins() -> Path:
    placeholder = maybe_neutral("fig_cartographie_besoins.png", "Cartographie synthétique des besoins prioritaires")
    if placeholder:
        return placeholder
    records = [(txt(f"H_R{i}", f"H{i}"), val(f"H_R{i}_MOY")) for i in range(1, 7)]
    zones = [
        ("Priorité haute", records[:2], NAVY),
        ("Priorité moyenne", records[2:4], GREEN),
        ("Priorité à planifier", records[4:], ORANGE),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.6), sharex=True)
    max_rank = max(r for _, r in records)
    for ax, (title, items, color) in zip(axes, zones):
        labels = [x[0] for x in items]
        values = [x[1] for x in items]
        ax.barh(labels, values, color=color, edgecolor=INK, linewidth=0.6)
        ax.invert_yaxis()
        ax.set_xlim(0, max_rank * 1.2)
        ax.set_title(title, color=INK)
        for i, v in enumerate(values):
            ax.text(v + 0.05, i, fr_num(v, 2), va="center", color=INK, fontsize=9)
    axes[0].set_xlabel("Rang moyen", color=INK)
    fig.suptitle("Cartographie synthétique des besoins prioritaires", fontweight="bold", color=INK, y=1.04)
    fig.tight_layout()
    return save(fig, "fig_cartographie_besoins.png")


CONCEPTUAL_GENERATORS = [
    fig_design_recherche,
    fig_organigramme_umg,
    fig_mediation_model,
]

STATISTICAL_GENERATORS = [
    fig_echantillon_instruments,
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
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Générer les figures de la thèse depuis un YAML de résultats")
    parser.add_argument("--yaml", default="data_collection/results.yaml", help="YAML de résultats à utiliser en mode data")
    parser.add_argument("--out-dir", default="figures", help="Dossier de sortie des figures")
    parser.add_argument("--mode", choices=["data", "neutral"], default="data", help="data = valeurs YAML ; neutral = figures d'attente")
    parser.add_argument("--only", choices=["all", "conceptual", "statistical"], default="all", help="Sous-ensemble de figures à générer")
    return parser.parse_args()


def main() -> None:
    global DATA, MODE, OUT_DIR
    args = parse_args()
    MODE = args.mode
    OUT_DIR = PROJECT_ROOT / args.out_dir
    DATA = {} if MODE == "neutral" else load_values(PROJECT_ROOT / args.yaml)

    if args.only == "conceptual":
        generators = CONCEPTUAL_GENERATORS
    elif args.only == "statistical":
        generators = STATISTICAL_GENERATORS
    else:
        generators = CONCEPTUAL_GENERATORS + STATISTICAL_GENERATORS

    generated = []
    for gen in generators:
        path = gen()
        generated.append(path)
        print(f"  ok {path.relative_to(PROJECT_ROOT)}")
    print(f"\n{len(generated)} figures générées dans {OUT_DIR.relative_to(PROJECT_ROOT)}/")


if __name__ == "__main__":
    main()
