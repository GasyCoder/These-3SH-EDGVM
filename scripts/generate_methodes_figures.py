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
    fig, ax = plt.subplots(figsize=(11.2, 6.0))
    setup(ax, (0, 12), (0.9, 7.2), "Écosystème des matériels et outils de recherche")
    for t, x, c in (("Collecte", 1.5, BLUE), ("Stockage", 4.4, GREEN), ("Analyse", 7.2, ORANGE), ("Restitution", 10.2, PURPLE)):
        box(ax, x, 6.45, t, w=2.3, h=0.6, face=c, edge=c, color=WHITE, bold=True, fs=9.4)
    for i, t in enumerate(("Questionnaire papier\nnuméroté", "Entretiens\naudio", "Observation\nterrain", "Documents\ninstitutionnels")):
        y = 5.35 - i * 1.0
        box(ax, 1.5, y, t, w=2.3, face=PALE_BLUE, edge=BLUE)
        arrow(ax, (2.68, y), (3.2, 4.45 if i < 2 else 4.1), color=BLUE)
    box(ax, 4.4, 4.3, "Fichiers protégés,\nhors ligne", w=2.3, h=0.95, face=PALE_GREEN, edge=GREEN, bold=True)
    box(ax, 4.4, 2.75, "Copies chiffrées\n(clé USB, disque externe)\nPapier sous clé", w=2.3, h=1.1, face=PALE_GREEN, edge=GREEN, fs=8.2)
    arrow(ax, (4.4, 3.8), (4.4, 3.34), color=GREEN)
    for t, y in (("Classeur de saisie, Python\ncontrôle, nettoyage", 5.35), ("Jamovi / statsmodels\nrégressions, médiation", 4.3), ("NVivo / MAXQDA\ncodage thématique", 3.25)):
        box(ax, 7.2, y, t, w=2.5, face=PALE_ORANGE, edge=ORANGE, fs=8.4)
        arrow(ax, (5.58, 4.3), (5.92, y), color=GREEN)
        arrow(ax, (8.48, y), (9.02, 4.3), color=ORANGE)
    box(ax, 10.2, 4.3, "Tableaux,\nfigures,\nmodèles", w=2.3, h=1.0, face=PALE_PURPLE, edge=PURPLE, bold=True)
    box(ax, 10.2, 2.75, "Manuscrit\nMarkdown -> DOCX", w=2.3, h=0.86, face=PALE_PURPLE, edge=PURPLE)
    arrow(ax, (10.2, 3.78), (10.2, 3.22), color=PURPLE)
    ax.text(0.35, 1.25, "Lecture : le protocole combine supports physiques, outils logiciels et procédures de sauvegarde pour assurer la traçabilité des données.", fontsize=7.7, color=MUTED)
    return save(fig, "fig_methodes_ecosysteme_outils.png")


def fig_echantillon_instruments() -> Path:
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.6, 4.3), gridspec_kw={"width_ratios": [1.22, 1], "wspace": 0.42})
    groupes = ["PAT\n(547 à l'UMG)", "Enseignants\n(≈ 500 à l'UMG)", "Étudiants\n(≈ 40 000 à l'UMG)"]
    umg, autres, h = [120, 100, 180], [29, 28, 28], 0.27
    for i in range(3):
        a.barh(i - 0.16, umg[i], height=h, color=BLUE, label="UMG" if i == 0 else None, zorder=3)
        a.barh(i + 0.16, autres[i], height=h, color=ORANGE, label="Cinq autres universités" if i == 0 else None, zorder=3)
        a.text(umg[i] + 3, i - 0.16, str(umg[i]), va="center", fontsize=9, color=INK)
        a.text(autres[i] + 3, i + 0.16, str(autres[i]), va="center", fontsize=9, color=INK)
    a.set_yticks(range(3), groupes, fontsize=8.8, color=INK)
    a.invert_yaxis()
    a.set_xlim(0, 210)
    a.set_xticks([0, 50, 100, 150, 200])
    a.tick_params(axis="x", labelsize=8.2, colors=MUTED, length=0)
    a.tick_params(axis="y", length=0)
    a.grid(axis="x", color=GRID, linewidth=0.6, zorder=0)
    for s in ("top", "right", "left"):
        a.spines[s].set_visible(False)
    a.spines["bottom"].set_color(GRID)
    a.set_xlabel("Questionnaires valides visés", fontsize=8.6, color=INK)
    a.legend(loc="lower left", bbox_to_anchor=(-0.01, 1.0), ncol=2, frameon=False, fontsize=8.4, handlelength=1.1, handleheight=0.9, columnspacing=1.4, borderaxespad=0.2)
    lignes = ["Questionnaire", "Entretiens", "Observation", "Documents"]
    oui = {(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 0), (3, 0), (3, 2)}
    b.set_xlim(-0.5, 2.5)
    b.set_ylim(3.5, -0.5)
    for y in range(5):
        b.axhline(y - 0.5, color=GRID, linewidth=0.6, zorder=0)
    for y in range(4):
        for x in range(3):
            if (y, x) in oui:
                b.scatter(x, y, s=150, color=BLUE, zorder=3)
    b.set_yticks(range(4), lignes, fontsize=8.8, color=INK)
    b.set_xticks(range(3), ["Q1\npratiques\net besoins", "Q2\nfacteurs\nexplicatifs", "Q3\nmécanisme\nd'appropriation"], fontsize=8.4, color=INK)
    b.xaxis.tick_top()
    b.tick_params(length=0)
    for s in b.spines.values():
        s.set_visible(False)
    fig.subplots_adjust(top=0.8)
    for ax, t in ((a, "(a) Échantillon visé par groupe"), (b, "(b) Instruments par question de recherche")):
        fig.text(ax.get_position().x0, 0.965, t, fontsize=10.6, fontweight="bold", color=INK, ha="left", va="bottom")
    return save(fig, "fig_echantillon_instruments.png")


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
        ax.text(9.2, y, label, ha="center", va="center", fontsize=9, fontweight="bold", color=WHITE, bbox=dict(boxstyle="circle,pad=0.28", facecolor=INK, edgecolor=INK))
    ax.text(9.62, 6.95, "pratiques et besoins", va="center", fontsize=8.4, color=INK)
    ax.text(9.62, 5.45, "facteurs explicatifs", va="center", fontsize=8.4, color=INK)
    ax.text(9.62, 2.55, "mécanisme d'appropriation", va="center", fontsize=8.4, color=INK)
    return save(fig, "fig_methodes_instruments_donnees.png")


def cadre(ax, x0: float, y0: float, x1: float, y1: float, titre: str) -> None:
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0.02,rounding_size=0.1", linewidth=0.9, facecolor="#F6F7F8", edgecolor=GRID, zorder=0))
    ax.text((x0 + x1) / 2, y1 - 0.2, titre, ha="center", va="center", fontsize=8.4, color=MUTED, fontweight="bold", zorder=3)


def fig_echantillonnage_mixte() -> Path:
    fig, ax = plt.subplots(figsize=(11.4, 5.9))
    setup(ax, (0, 12.4), (0.8, 7.1), "Plan d'échantillonnage mixte")
    cadre(ax, 0.2, 2.75, 3.6, 6.7, "Population cible")
    for t, y, c, f in (("PAT", 5.75, GREEN, PALE_GREEN), ("Enseignants", 4.8, BLUE, PALE_BLUE), ("Étudiants", 3.85, ORANGE, PALE_ORANGE)):
        box(ax, 1.9, y, t, w=2.3, h=0.66, face=f, edge=c, bold=True)
    ax.text(1.9, 3.12, "Les responsables institutionnels\nrépondent dans leur groupe", ha="center", va="center", fontsize=7.8, color=INK)
    cadre(ax, 4.7, 2.75, 12.2, 6.7, "Cas principal : UMG")
    box(ax, 6.5, 5.55, "Volet quantitatif\nquotas par groupe\n300-400 questionnaires", w=2.95, h=1.1, face=PALE_BLUE, edge=BLUE, bold=True)
    box(ax, 6.5, 3.6, "Volet qualitatif\nsélection intentionnelle\n30-40 entretiens", w=2.95, h=1.1, face=PALE_GREEN, edge=GREEN, bold=True)
    box(ax, 10.5, 5.55, "Tests statistiques\ncomparaisons,\nrégressions, médiation", w=2.7, h=1.1, face=WHITE, edge=BLUE)
    box(ax, 10.5, 3.6, "Saturation théorique\ncas contrastés,\nexplication des scores", w=2.7, h=1.1, face=WHITE, edge=GREEN)
    arrow(ax, (3.62, 4.75), (4.98, 5.5), color=BLUE)
    arrow(ax, (3.62, 4.65), (4.98, 3.7), color=GREEN)
    arrow(ax, (8.02, 5.55), (9.1, 5.55), color=BLUE)
    arrow(ax, (8.02, 3.6), (9.1, 3.6), color=GREEN)
    box(ax, 8.45, 1.3, "Cadrage externe : cinq autres universités publiques\n60-85 questionnaires auprès des trois mêmes groupes, 4-6 entretiens", w=7.4, h=0.85, face=PALE_ORANGE, edge=ORANGE, bold=True)
    arrow(ax, (8.45, 1.75), (8.45, 2.74), color=ORANGE, label="mise en perspective")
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
    fig, ax = plt.subplots(figsize=(11.6, 5.9))
    setup(ax, (0, 13.2), (0.9, 7.2), "Pipeline de traitement, d'analyse et de triangulation")
    box(ax, 1.25, 6.0, "Questionnaires\npapier numérotés", w=2.2, h=1.05, face=PALE_BLUE, edge=BLUE, bold=True)
    box(ax, 1.25, 4.0, "Entretiens\nobservations\ndocuments", w=2.2, h=1.05, face=PALE_GREEN, edge=GREEN, bold=True)
    box(ax, 3.95, 6.0, "Saisie contrôlée,\ndouble saisie,\nnettoyage", w=2.1, h=1.05, face=WHITE, edge=BLUE)
    box(ax, 3.95, 4.0, "Retranscription,\nanonymisation,\ncodage", w=2.1, h=1.05, face=WHITE, edge=GREEN)
    box(ax, 6.75, 6.0, "Scores composites,\nfiabilité, tests appariés,\nrégressions, médiation", w=2.45, h=1.05, face=PALE_ORANGE, edge=ORANGE, fs=8.4)
    box(ax, 6.75, 4.0, "Thèmes,\nmatrices de cas,\nverbatims", w=2.45, h=1.05, face=PALE_PURPLE, edge=PURPLE)
    for y, c, d in ((6.0, BLUE, ORANGE), (4.0, GREEN, PURPLE)):
        arrow(ax, (2.38, y), (2.88, y), color=c)
        arrow(ax, (5.03, y), (5.5, y), color=d)
    box(ax, 9.45, 5.0, "Triangulation\nconvergence,\ncomplémentarité,\ndivergence", w=1.95, h=1.35, face=PALE_RED, edge=RED, bold=True, fs=8.4)
    arrow(ax, (8.0, 6.0), (8.45, 5.45), color=ORANGE)
    arrow(ax, (8.0, 4.0), (8.45, 4.55), color=PURPLE)
    box(ax, 11.95, 5.0, "Méta-inférences\nréponses Q1-Q3\nhypothèses H1-H3", w=2.05, h=1.35, face=WHITE, edge=INK, bold=True, fs=8.4)
    arrow(ax, (10.45, 5.0), (10.9, 5.0), color=RED)
    box(ax, 9.45, 1.85, "Journal de terrain, notebooks Python,\nfichiers Jamovi, matrices de codage", w=4.6, h=0.95, face="#F6F7F8", edge=MUTED)
    arrow(ax, (9.45, 4.3), (9.45, 2.36), color=MUTED, label="chaîne d'évidence")
    arrow(ax, (11.95, 4.3), (11.0, 2.36), color=MUTED)
    return save(fig, "fig_methodes_pipeline_analyse.png")


def main() -> None:
    paths = [
        fig_ecosysteme_outils(),
        fig_echantillon_instruments(),
        fig_instruments_donnees(),
        fig_echantillonnage_mixte(),
        fig_chronogramme_collecte(),
        fig_pipeline_analyse(),
    ]
    for path in paths:
        print(path)


if __name__ == "__main__":
    main()
