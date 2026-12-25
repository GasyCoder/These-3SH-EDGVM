#!/usr/bin/env python3
"""Génère la matrice AFOM/SWOT de l'UMG : points à vérifier par l'enquête D2, avec les questions correspondantes."""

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


def wrapped_items(items: list[str], width: int = 50) -> str:
    lines: list[str] = []
    for item in items:
        wrapped = textwrap.wrap(item, width=width)
        if not wrapped:
            continue
        if lines:
            lines.append("")
        lines.append("• " + wrapped[0])
        for cont in wrapped[1:]:
            lines.append("   " + cont)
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
    ax.text(x + 0.28, y + 2.02, wrapped_items(items), ha="left", va="top", fontsize=10.4, color=INK, linespacing=1.12)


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
        "Points à vérifier par l'enquête, avec les questions correspondantes",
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
        "Facteurs internes favorables",
        [
            "Usages numériques quotidiens dans la coordination (question 4).",
            "Personnes capables d'aider leurs collègues et de faire vivre un outil (questions 11, 12 et 17).",
            "Outils de l'université déjà en service (questions 6 et 21).",
        ],
        PALE_BLUE,
        BLUE,
    )
    quadrant(
        ax,
        5.3,
        3.25,
        "Faiblesses",
        "Facteurs internes défavorables",
        [
            "Règles absentes, peu connues ou peu appliquées (question 15).",
            "Double saisie, impressions et maintien du papier (questions 4 et 18).",
            "Formation et aide de proximité insuffisantes (questions 11 et 13).",
        ],
        PALE_ORANGE,
        ORANGE,
    )
    quadrant(
        ax,
        0.3,
        0.1,
        "Opportunités",
        "Facteurs externes favorables",
        [
            "Orientations nationales et partenariats en faveur de la dématérialisation (documents, entretiens).",
            "Cadres francophones de gouvernance numérique (documents).",
            "IA générative, si un cadre d'usage est défini (questions 6 et 15).",
        ],
        PALE_GREEN,
        GREEN,
    )
    quadrant(
        ax,
        5.3,
        0.1,
        "Menaces",
        "Facteurs externes ou risques",
        [
            "Dépendance à des outils grand public et perte de maîtrise des données (questions 6 et 18).",
            "Coupures d'électricité, connexion instable et coût de l'accès (questions 8 à 10).",
            "Résistances si la formalisation retire aux acteurs leurs marges d'action (entretiens).",
        ],
        PALE_RED,
        RED,
    )

    ax.text(
        5.2,
        -0.18,
        "Grille établie avant l'enquête, à partir de la littérature et des documents. Chaque point sera confirmé, corrigé ou retiré. D'après l'usage de l'AFOM par Mocquet.",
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
