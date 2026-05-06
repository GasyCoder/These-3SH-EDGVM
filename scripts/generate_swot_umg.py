#!/usr/bin/env python3
"""Génère la matrice AFOM/SWOT de la transformation numérique à l'UMG."""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

INK = "#18232E"
MUTED = "#596875"
BLUE = "#245B9D"
GREEN = "#2D7A51"
ORANGE = "#D28B2A"
RED = "#C93333"
PALE_BLUE = "#E8F1FA"
PALE_GREEN = "#E9F3ED"
PALE_ORANGE = "#FBF0DE"
PALE_RED = "#FBE9E7"
WHITE = "#FFFFFF"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "figure.dpi": 260,
        "savefig.dpi": 260,
        "savefig.bbox": "tight",
        "savefig.facecolor": WHITE,
    }
)


def wrapped_items(items: list[str], width: int = 42) -> str:
    lines: list[str] = []
    for item in items:
        wrapped = textwrap.wrap(item, width=width)
        if not wrapped:
            continue
        lines.append("• " + wrapped[0])
        for cont in wrapped[1:]:
            lines.append("  " + cont)
    return "\n".join(lines)


def quadrant(ax, x: float, y: float, title: str, subtitle: str, items: list[str], face: str, edge: str) -> None:
    box = FancyBboxPatch(
        (x, y),
        4.8,
        3.0,
        boxstyle="round,pad=0.05,rounding_size=0.09",
        linewidth=1.25,
        edgecolor=edge,
        facecolor=face,
    )
    ax.add_patch(box)
    ax.text(x + 0.25, y + 2.62, title, ha="left", va="center", fontsize=13, color=edge, fontweight="bold")
    ax.text(x + 0.25, y + 2.34, subtitle, ha="left", va="center", fontsize=8.2, color=MUTED)
    ax.text(x + 0.28, y + 1.92, wrapped_items(items), ha="left", va="top", fontsize=9.1, color=INK, linespacing=1.18)


def fig_afom() -> Path:
    fig, ax = plt.subplots(figsize=(11.8, 7.1))
    ax.set_xlim(0, 10.4)
    ax.set_ylim(0, 7.25)
    ax.set_axis_off()

    ax.text(
        5.2,
        6.9,
        "Matrice AFOM/SWOT de la transformation numérique à l'UMG",
        ha="center",
        va="center",
        fontsize=16,
        color=INK,
        fontweight="bold",
    )
    ax.text(
        5.2,
        6.55,
        "Lecture stratégique des résultats : forces et faiblesses internes, opportunités et menaces externes",
        ha="center",
        va="center",
        fontsize=9.2,
        color=MUTED,
    )

    quadrant(
        ax,
        0.3,
        3.25,
        "Atouts / Forces",
        "Facteurs internes à consolider",
        [
            "Usages numériques quotidiens déjà présents dans la coordination pédagogique et administrative.",
            "Acteurs relais capables de bricoler, former les pairs et maintenir les routines de service.",
            "Premiers outils et données disponibles pour construire un baromètre annuel de l'appropriation.",
        ],
        PALE_BLUE,
        BLUE,
    )
    quadrant(
        ax,
        5.3,
        3.25,
        "Faiblesses",
        "Facteurs internes à corriger",
        [
            "Absence de schéma directeur numérique explicite et de règles partagées entre services.",
            "Fragmentation des outils, ressaisies, faible interopérabilité et coexistence durable du papier.",
            "Formation, support de proximité et reconnaissance des compétences encore insuffisants.",
        ],
        PALE_ORANGE,
        ORANGE,
    )
    quadrant(
        ax,
        0.3,
        0.1,
        "Opportunités",
        "Facteurs externes à saisir",
        [
            "Orientations nationales et partenariats capables d'appuyer la dématérialisation progressive.",
            "Cadres francophones de gouvernance numérique, d'agilité organisationnelle et d'indicateurs.",
            "IA générative et outils collaboratifs comme leviers, si un cadre responsable est défini.",
        ],
        PALE_GREEN,
        GREEN,
    )
    quadrant(
        ax,
        5.3,
        0.1,
        "Menaces",
        "Facteurs externes ou systémiques à maîtriser",
        [
            "Dépendance à des outils grand public et risque de perte, fuite ou non-traçabilité des données.",
            "Fracture de connectivité, instabilité budgétaire et vieillissement rapide des équipements.",
            "Résistance au changement si la formalisation retire aux acteurs leurs marges d'action sans compensation.",
        ],
        PALE_RED,
        RED,
    )

    ax.text(
        5.2,
        -0.18,
        "Synthèse issue de la triangulation questionnaire, entretiens et observations ; grille inspirée de l'analyse stratégique mobilisée par Mocquet.",
        ha="center",
        va="center",
        fontsize=8.1,
        color=MUTED,
    )
    out = OUT_DIR / "fig_afom_transformation_numerique_umg.png"
    fig.savefig(out, format="png")
    plt.close(fig)
    return out


def main() -> None:
    print(fig_afom())


if __name__ == "__main__":
    main()
