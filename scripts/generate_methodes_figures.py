"""Génère les figures de la partie Matériels et Méthodes.

Ces figures sont des schémas de protocole. Elles ne dépendent pas des résultats
statistiques et peuvent donc rester stables dans le manuscrit source.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle


PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = PROJECT_ROOT / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

INK = "#18232E"
MUTED = "#596875"
BLUE = "#245B9D"
GREEN = "#2D7A51"
ORANGE = "#D28B2A"
RED = "#C93333"
PURPLE = "#6B4EA0"
TEAL = "#1F8A8A"
PALE_BLUE = "#E8F1FA"
PALE_GREEN = "#E9F3ED"
PALE_ORANGE = "#FBF0DE"
PALE_RED = "#FBE9E7"
PALE_PURPLE = "#F0ECF8"
WHITE = "#FFFFFF"
GRID = "#D2DBE3"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.edgecolor": INK,
        "axes.linewidth": 0.8,
        "savefig.dpi": 260,
        "figure.dpi": 260,
        "savefig.bbox": "tight",
        "savefig.facecolor": "white",
    }
)


def save(fig: plt.Figure, name: str) -> Path:
    path = OUT_DIR / name
    fig.savefig(path, format="png")
    plt.close(fig)
    return path


def box(
    ax,
    x: float,
    y: float,
    text: str,
    *,
    w: float = 2.2,
    h: float = 0.72,
    face: str = WHITE,
    edge: str = BLUE,
    color: str = INK,
    bold: bool = False,
    fs: float = 8.8,
) -> None:
    patch = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        linewidth=1.05,
        facecolor=face,
        edgecolor=edge,
        zorder=2,
    )
    ax.add_patch(patch)
    ax.text(
        x,
        y,
        text,
        ha="center",
        va="center",
        color=color,
        fontsize=fs,
        fontweight="bold" if bold else "normal",
        linespacing=1.13,
        zorder=3,
    )


def arrow(ax, start, end, *, color=BLUE, lw=1.25, label: str | None = None, fs: float = 7.6) -> None:
    arr = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=12,
        linewidth=lw,
        color=color,
        shrinkA=4,
        shrinkB=4,
        zorder=1,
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
            fontsize=fs,
            color=INK,
            bbox=dict(facecolor=WHITE, edgecolor="none", pad=1.3),
            zorder=4,
        )


def setup(ax, xlim=(0, 10), ylim=(0, 7), title: str = "") -> None:
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_axis_off()
    if title:
        ax.set_title(title, fontsize=12.2, fontweight="bold", color=INK, pad=13)


def fig_ecosysteme_outils() -> Path:
    fig, ax = plt.subplots(figsize=(11.2, 6.2))
    setup(ax, (0, 12), (0, 7.2), "Écosystème des matériels et outils de recherche")

    phases = [
        ("Collecte", 1.5, BLUE, PALE_BLUE),
        ("Stockage", 4.2, GREEN, PALE_GREEN),
        ("Analyse", 6.9, ORANGE, PALE_ORANGE),
        ("Restitution", 9.7, PURPLE, PALE_PURPLE),
    ]
    for label, x, edge, face in phases:
        box(ax, x, 6.35, label, w=2.1, h=0.62, face=edge, edge=edge, color=WHITE, bold=True, fs=9.4)

    collection = [
        "Questionnaire\npapier/en ligne",
        "Entretiens\naudio",
        "Observation\nterrain",
        "Documents\ninstitutionnels",
    ]
    for i, text in enumerate(collection):
        box(ax, 1.5, 5.1 - i * 0.95, text, w=2.35, face=PALE_BLUE, edge=BLUE)
        arrow(ax, (2.55, 5.1 - i * 0.95), (3.15, 4.15), color=BLUE)

    box(ax, 4.2, 4.15, "Dépôt sécurisé\nlocal + cloud", w=2.35, h=0.86, face=PALE_GREEN, edge=GREEN, bold=True)
    box(ax, 4.2, 2.85, "Sauvegardes\nUSB chiffrée\narchives finales", w=2.35, h=1.05, face=PALE_GREEN, edge=GREEN)
    arrow(ax, (4.2, 3.7), (4.2, 3.35), color=GREEN)

    analyses = [
        ("Python / pandas\nnettoyage", 6.9, 5.05),
        ("Jamovi / statsmodels\nrégressions", 6.9, 4.05),
        ("NVivo / MAXQDA\ncodage thématique", 6.9, 3.05),
    ]
    for text, x, y in analyses:
        box(ax, x, y, text, w=2.55, face=PALE_ORANGE, edge=ORANGE)
        arrow(ax, (5.25, 4.15), (5.65, y), color=GREEN)
        arrow(ax, (8.15, y), (8.58, 4.05), color=ORANGE)

    box(ax, 9.7, 4.05, "Tableaux,\nfigures,\nmodèles", w=2.25, h=1.0, face=PALE_PURPLE, edge=PURPLE, bold=True)
    box(ax, 9.7, 2.65, "Manuscrit\nMarkdown -> DOCX", w=2.25, h=0.86, face=PALE_PURPLE, edge=PURPLE)
    arrow(ax, (9.7, 3.55), (9.7, 3.1), color=PURPLE)

    ax.text(
        0.02,
        0.08,
        "Lecture : le protocole combine supports physiques, outils logiciels et procédures de sauvegarde pour assurer la traçabilité des données.",
        transform=ax.transAxes,
        fontsize=7.7,
        color=MUTED,
    )
    return save(fig, "fig_methodes_ecosysteme_outils.png")


def fig_instruments_donnees() -> Path:
    fig, ax = plt.subplots(figsize=(11.2, 6.4))
    setup(ax, (0, 12), (0, 7.4), "Articulation des instruments et des données produites")

    box(ax, 1.3, 6.35, "Questionnaire\nstructuré", w=2.25, face=PALE_BLUE, edge=BLUE, bold=True)
    box(ax, 1.3, 4.85, "Entretiens\nsemi-directifs", w=2.25, face=PALE_GREEN, edge=GREEN, bold=True)
    box(ax, 1.3, 3.35, "Observation\nstandardisée", w=2.25, face=PALE_ORANGE, edge=ORANGE, bold=True)
    box(ax, 1.3, 1.85, "Analyse\ndocumentaire", w=2.25, face=PALE_PURPLE, edge=PURPLE, bold=True)

    box(ax, 4.25, 6.35, "Scores,\nfréquences,\nclassements", w=2.35, face=WHITE, edge=BLUE)
    box(ax, 4.25, 4.85, "Récits,\njustifications,\nconflits d'usage", w=2.35, face=WHITE, edge=GREEN)
    box(ax, 4.25, 3.35, "Gestes visibles,\nsupports papier/numérique", w=2.35, face=WHITE, edge=ORANGE)
    box(ax, 4.25, 1.85, "Règles,\nprocédures,\ntraces institutionnelles", w=2.35, face=WHITE, edge=PURPLE)

    for y, color in [(6.35, BLUE), (4.85, GREEN), (3.35, ORANGE), (1.85, PURPLE)]:
        arrow(ax, (2.45, y), (3.05, y), color=color)
        arrow(ax, (5.45, y), (6.45, 4.1), color=color)

    box(ax, 7.35, 4.1, "Matrice de\ntriangulation", w=2.25, h=1.0, face=PALE_RED, edge=RED, bold=True)
    box(ax, 10.25, 4.1, "Constats robustes\nconvergences,\ndivergences,\nexplications", w=2.45, h=1.2, face=WHITE, edge=INK, bold=True)
    arrow(ax, (8.5, 4.1), (9.0, 4.1), color=RED)

    for y, label in [(6.95, "Q1"), (5.45, "Q2"), (2.55, "Q3")]:
        ax.text(10.25, y, label, ha="center", va="center", fontsize=9, fontweight="bold", color=WHITE, bbox=dict(boxstyle="circle,pad=0.28", facecolor=INK, edgecolor=INK))
    ax.text(10.75, 6.95, "pratiques effectives", va="center", fontsize=8.4, color=INK)
    ax.text(10.75, 5.45, "facteurs explicatifs", va="center", fontsize=8.4, color=INK)
    ax.text(10.75, 2.55, "besoins et conditions", va="center", fontsize=8.4, color=INK)
    return save(fig, "fig_methodes_instruments_donnees.png")


def fig_echantillonnage_mixte() -> Path:
    fig, ax = plt.subplots(figsize=(11.2, 6.3))
    setup(ax, (0, 12), (0, 7.2), "Plan d'échantillonnage mixte")

    box(ax, 1.4, 5.7, "Population cible\nUMG", w=2.4, h=0.9, face=WHITE, edge=INK, bold=True)
    groups = [
        ("Enseignants", 4.0, 6.35, BLUE, PALE_BLUE),
        ("PAT", 4.0, 5.15, GREEN, PALE_GREEN),
        ("Étudiants", 4.0, 3.95, ORANGE, PALE_ORANGE),
        ("Responsables", 4.0, 2.75, PURPLE, PALE_PURPLE),
    ]
    for label, x, y, edge, face in groups:
        box(ax, x, y, label, w=2.1, face=face, edge=edge, bold=True)
        arrow(ax, (2.55, 5.55), (2.95, y), color=edge)

    box(ax, 6.7, 5.75, "Volet quantitatif\nstratifié non proportionnel\n300-400 UMG", w=3.0, h=1.05, face=PALE_BLUE, edge=BLUE, bold=True)
    box(ax, 6.7, 3.35, "Volet qualitatif\nsélection intentionnelle\n30-40 entretiens", w=3.0, h=1.05, face=PALE_GREEN, edge=GREEN, bold=True)
    for _, _, y, edge, _ in groups:
        arrow(ax, (5.05, y), (5.35, 5.75 if y >= 5 else 3.35), color=edge)

    box(ax, 10.2, 5.75, "Tests statistiques\ncomparaisons,\nrégressions,\nmédiation", w=2.6, h=1.1, face=WHITE, edge=BLUE)
    box(ax, 10.2, 3.35, "Saturation théorique\ncas contrastés,\nexplication des scores", w=2.6, h=1.1, face=WHITE, edge=GREEN)
    box(ax, 10.2, 1.35, "Comparaison externe\n5 universités publiques", w=2.6, h=0.9, face=PALE_ORANGE, edge=ORANGE, bold=True)

    arrow(ax, (8.2, 5.75), (8.9, 5.75), color=BLUE)
    arrow(ax, (8.2, 3.35), (8.9, 3.35), color=GREEN)
    arrow(ax, (6.7, 2.8), (9.1, 1.75), color=ORANGE, label="mise en perspective")
    return save(fig, "fig_methodes_echantillonnage_mixte.png")


def fig_chronogramme_collecte() -> Path:
    fig, ax = plt.subplots(figsize=(11.5, 5.7))
    ax.set_xlim(0.5, 12.5)
    ax.set_ylim(0, 8.6)
    ax.set_facecolor("white")
    ax.set_yticks([])
    ax.set_xticks(range(1, 13))
    ax.set_xlabel("Mois du protocole de terrain", color=INK)
    ax.xaxis.set_label_coords(0.5, -0.055)
    ax.tick_params(axis="x", colors=INK, labelsize=8.5)
    for spine in ["left", "right", "top"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color(INK)
    ax.grid(axis="x", linestyle=":", linewidth=0.7, color=GRID)

    tasks = [
        ("Finalisation instruments", 1, 1.0, BLUE),
        ("Pré-test instruments", 2, 0.75, BLUE),
        ("Ajustement après pré-test", 2.75, 0.25, BLUE),
        ("Questionnaire UMG", 3, 2.0, GREEN),
        ("Questionnaire universités comparatives", 4, 1.5, GREEN),
        ("Nettoyage et analyses descriptives", 5, 1.0, ORANGE),
        ("Transition QUAN -> QUAL", 6, 1.0, PURPLE),
        ("Entretiens et observations", 7, 2.5, RED),
        ("Retranscription et codage", 8, 2.0, RED),
        ("Analyse documentaire", 1, 9.0, TEAL),
        ("Triangulation et rédaction", 10, 2.0, INK),
    ]
    for i, (label, start, duration, color) in enumerate(tasks):
        y = 8.0 - i * 0.68
        ax.barh(y, duration, left=start, height=0.38, color=color, alpha=0.88)
        ax.text(start + duration + 0.08, y, label, va="center", ha="left", fontsize=8.2, color=INK)

    ax.set_title("Chronogramme graphique de collecte et de traitement des données", fontsize=12.2, fontweight="bold", color=INK, pad=12)
    fig.text(
        0.015,
        0.015,
        "Lecture : l'analyse documentaire traverse tout le protocole ; la phase qualitative est déclenchée après les premiers résultats quantitatifs.",
        fontsize=7.6,
        color=MUTED,
    )
    return save(fig, "fig_methodes_chronogramme.png")


def fig_pipeline_analyse() -> Path:
    fig, ax = plt.subplots(figsize=(11.4, 6.7))
    setup(ax, (0, 12.8), (0, 7.8), "Pipeline de traitement, d'analyse et de triangulation")

    box(ax, 1.2, 6.35, "Questionnaires\npapier + en ligne", w=2.2, face=PALE_BLUE, edge=BLUE, bold=True)
    box(ax, 1.2, 4.25, "Entretiens\nobservations\ndocuments", w=2.2, h=1.05, face=PALE_GREEN, edge=GREEN, bold=True)

    box(ax, 3.8, 6.35, "Saisie,\nfusion,\nnettoyage", w=2.1, h=1.0, face=WHITE, edge=BLUE)
    box(ax, 3.8, 4.25, "Retranscription,\nanonymisation,\ncodage", w=2.1, h=1.0, face=WHITE, edge=GREEN)
    arrow(ax, (2.3, 6.35), (2.75, 6.35), color=BLUE)
    arrow(ax, (2.3, 4.25), (2.75, 4.25), color=GREEN)

    box(ax, 6.3, 6.35, "Scores composites\nalpha Cronbach\nANOVA/régressions", w=2.45, h=1.1, face=PALE_ORANGE, edge=ORANGE)
    box(ax, 6.3, 4.25, "Thèmes,\nmatrices de cas,\nverbatims", w=2.45, h=1.1, face=PALE_PURPLE, edge=PURPLE)
    arrow(ax, (4.85, 6.35), (5.05, 6.35), color=ORANGE)
    arrow(ax, (4.85, 4.25), (5.05, 4.25), color=PURPLE)

    box(ax, 8.9, 5.35, "Triangulation\nconvergence /\ndivergence", w=2.25, h=1.15, face=PALE_RED, edge=RED, bold=True)
    arrow(ax, (7.5, 6.25), (7.85, 5.75), color=ORANGE)
    arrow(ax, (7.5, 4.35), (7.85, 4.95), color=PURPLE)

    box(ax, 11.15, 5.35, "Méta-inférences\nréponses Q1-Q3\nhypothèses H1-H3", w=2.25, h=1.25, face=WHITE, edge=INK, bold=True)
    arrow(ax, (10.05, 5.35), (10.25, 5.35), color=RED)

    box(ax, 6.3, 1.75, "Journal de terrain,\nnotebooks Python,\nfichiers Jamovi,\nmatrices de codage", w=4.4, h=1.05, face="#F6F7F8", edge=MUTED)
    arrow(ax, (8.4, 4.8), (7.05, 2.35), color=MUTED, label="chaîne d'évidence")
    arrow(ax, (10.75, 4.75), (7.95, 2.35), color=MUTED)

    return save(fig, "fig_methodes_pipeline_analyse.png")


def main() -> None:
    paths = [
        fig_ecosysteme_outils(),
        fig_instruments_donnees(),
        fig_echantillonnage_mixte(),
        fig_chronogramme_collecte(),
        fig_pipeline_analyse(),
    ]
    for path in paths:
        print(path)


if __name__ == "__main__":
    main()
