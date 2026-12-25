"""Génère le schéma intégrateur du chapitre 3.

Le schéma relie les niveaux d'analyse, les cadres théoriques et les variables
du modèle empirique. Il reste indépendant des données statistiques.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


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
PALE_TEAL = "#E5F4F4"
WHITE = "#FFFFFF"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9.3,
        "savefig.dpi": 260,
        "figure.dpi": 260,
        "savefig.facecolor": "white",
    }
)


def box(
    ax,
    x: float,
    y: float,
    text: str,
    *,
    w: float,
    h: float,
    face: str = WHITE,
    edge: str = BLUE,
    color: str = INK,
    fs: float = 8.4,
    bold: bool = False,
    radius: float = 0.08,
) -> None:
    patch = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle=f"round,pad=0.04,rounding_size={radius}",
        linewidth=1.1,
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
        linespacing=1.12,
        zorder=3,
    )


def arrow(ax, start, end, *, color=BLUE, lw=1.25, dashed: bool = False, dotted: bool = False, rad: float = 0.0, label: str | None = None) -> None:
    arr = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=13,
        linewidth=lw,
        linestyle=":" if dotted else "--" if dashed else "-",
        connectionstyle=f"arc3,rad={rad}",
        color=color,
        shrinkA=5,
        shrinkB=5,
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
            fontsize=7.5,
            color=INK,
            bbox=dict(facecolor=WHITE, edgecolor="none", pad=1.2),
            zorder=4,
        )


def main() -> None:
    fig, ax = plt.subplots(figsize=(13.2, 7.3))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.set_axis_off()

    ax.text(
        7,
        7.72,
        "Schéma intégrateur du cadre théorique et du modèle conceptuel",
        ha="center",
        va="center",
        fontsize=13.2,
        fontweight="bold",
        color=INK,
    )
    ax.text(
        7,
        7.35,
        "Pratiques et gestion pédagogique (priorité d'analyse) et administrative face à la transformation numérique",
        ha="center",
        va="center",
        fontsize=8.8,
        color=MUTED,
    )

    levels = [
        ("Macro institutionnel", 6.55, PALE_PURPLE, PURPLE, "Heeks\nDesign-reality gap\nThéorie institutionnelle"),
        ("Méso organisationnel", 4.75, PALE_BLUE, BLUE, "Weill & Ross\nDe Haes & Van Grembergen\nAlignement stratégique\nBiens communs"),
        ("Micro pratiques", 2.95, PALE_GREEN, GREEN, "Giddens / Orlikowski\nPractice lens\nAlter\nCrozier & Friedberg"),
    ]
    for label, y, face, edge, frames in levels:
        box(ax, 1.25, y, label, w=2.2, h=0.72, face=edge, edge=edge, color=WHITE, bold=True, fs=8.7)
        box(ax, 4.05, y, frames, w=2.65, h=1.18, face=face, edge=edge, fs=8.2)
        arrow(ax, (5.42, y), (6.12, y), color=edge)

    box(
        ax,
        7.35,
        6.55,
        "Facteurs réglementaires\net institutionnels\n(normes, règles,\nstratégies)",
        w=2.55,
        h=1.15,
        face=PALE_PURPLE,
        edge=PURPLE,
        fs=8.1,
    )
    box(
        ax,
        7.35,
        4.75,
        "Facteurs organisationnels\net matériels\n(coordination, rôles,\ninfrastructures)",
        w=2.55,
        h=1.18,
        face=PALE_BLUE,
        edge=BLUE,
        fs=8.1,
    )
    box(
        ax,
        7.35,
        2.95,
        "Facteurs humains\n(compétences, utilité\nperçue, conditions\nfacilitatrices)",
        w=2.55,
        h=1.18,
        face=PALE_GREEN,
        edge=GREEN,
        fs=8.1,
    )

    box(
        ax,
        10.1,
        4.75,
        "Appropriation\nnumérique\n(médiateur)",
        w=1.6,
        h=1.1,
        face=PALE_ORANGE,
        edge=ORANGE,
        bold=True,
        fs=8.5,
    )
    box(
        ax,
        12.75,
        5.55,
        "Transformation des\npratiques pédagogiques\n(enseignements,\névaluation, suivi)",
        w=2.3,
        h=1.15,
        face=PALE_TEAL,
        edge=TEAL,
        bold=True,
        fs=7.9,
    )
    box(
        ax,
        12.75,
        3.95,
        "Transformation des\npratiques administratives\n(inscriptions, dossiers,\ntraçabilité)",
        w=2.3,
        h=1.15,
        face=WHITE,
        edge=TEAL,
        fs=7.9,
    )

    # cadre réglementaire : lecture qualitative et documentaire, hors du test statistique
    arrow(ax, (8.65, 6.55), (10.3, 5.36), color=PURPLE, dotted=True, lw=1.6, rad=-0.32)
    # médiation testée (H3) : facteurs organisationnels et humains, puis pratiques
    arrow(ax, (8.65, 4.75), (9.28, 4.75), color=BLUE, lw=1.6)
    arrow(ax, (8.65, 3.1), (9.45, 4.14), color=GREEN, lw=1.6)
    arrow(ax, (10.95, 4.95), (11.6, 5.4), color=ORANGE, lw=1.6)
    arrow(ax, (10.95, 4.55), (11.6, 4.1), color=ORANGE, lw=1.6)
    # effets directs contrôlés
    arrow(ax, (8.65, 5.12), (11.6, 5.8), color=BLUE, dashed=True, rad=-0.12)
    arrow(ax, (8.65, 2.85), (11.6, 3.65), color=GREEN, dashed=True, rad=0.12)

    box(
        ax,
        10.1,
        1.75,
        "TAM / UTAUT\nopérationnalisent\nl'acceptation et\nles conditions facilitatrices",
        w=2.45,
        h=1.0,
        face=PALE_RED,
        edge=RED,
        fs=7.8,
    )
    arrow(ax, (8.85, 1.9), (7.9, 2.33), color=RED, lw=1.0)

    ax.text(
        7,
        0.85,
        "Lecture : les cadres pivots structurent les niveaux d'analyse ; les modèles d'adoption et de changement servent surtout à opérationnaliser les variables.\n"
        "Liens pleins : médiation par l'appropriation (H3). Tirets : effets directs contrôlés. Pointillés : cadre réglementaire, lu par les documents et les entretiens, hors du test statistique.",
        ha="center",
        va="center",
        fontsize=7.8,
        color=MUTED,
        linespacing=1.18,
    )

    out = OUT_DIR / "fig_modele_integrateur_cadre_theorique.png"
    fig.savefig(out, format="png", bbox_inches="tight")
    plt.close(fig)
    print(out)


if __name__ == "__main__":
    main()
