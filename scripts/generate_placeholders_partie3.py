"""Regenerate Part III figures as empty placeholder templates.

Each placeholder shows the figure title and the mention
'[À générer après collecte des données]' inside a single sober frame.
Palette and typography stay aligned with generate_charts.py.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

NAVY = "#2C3E50"
SLATE = "#566573"
LIGHT = "#FFFFFF"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.edgecolor": NAVY,
    "axes.linewidth": 1.0,
})


PLACEHOLDERS = [
    ("fig_repartition_socio.png", "Figure 1 : Répartition sociodémographique"),
    ("fig_competences.png", "Figure 2 : Distribution des compétences numériques perçues"),
    ("fig_infrastructure.png", "Figure 3 : État de l'infrastructure numérique"),
    ("fig_scores_etab.png", "Figure 4 : Scores composites par établissement"),
    ("fig_pedago_items.png", "Figure 5 : Pratiques numériques en gestion pédagogique"),
    ("fig_admin_items.png", "Figure 6 : Pratiques numériques en gestion administrative"),
    ("fig_comparaison_umg.png", "Figure 7 : Comparaison UMG vs universités comparatives"),
    ("fig_besoins_rang.png", "Figure 8 : Classement des besoins prioritaires"),
    ("fig_correlation_matrix.png", "Figure 9 : Matrice de corrélation entre les scores"),
    ("fig_regression_c.png", "Figure 10 : Régression hiérarchique sur C_SCORE"),
    ("fig_regression_d.png", "Figure 11 : Régression hiérarchique sur D_SCORE"),
    ("fig_mediation_model.png", "Figure 12 : Modèle de médiation"),
    ("fig_triangulation.png", "Figure 13 : Triangulation quali / quanti"),
    ("fig_profils_types.png", "Figure 14 : Profils types d'acteurs"),
    ("fig_cartographie_besoins.png", "Figure 15 : Cartographie des besoins"),
]


def build_placeholder(filename: str, title: str) -> None:
    fig, ax = plt.subplots(figsize=(8.5, 5.2), dpi=220)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")

    frame = FancyBboxPatch(
        (2.1, 2.1),
        5.8,
        1.8,
        boxstyle="round,pad=0.22,rounding_size=0.18",
        linewidth=1.1,
        edgecolor=SLATE,
        facecolor=LIGHT,
    )
    ax.add_patch(frame)

    ax.text(
        5.0,
        3.35,
        title,
        ha="center",
        va="center",
        fontsize=14,
        color=NAVY,
    )
    ax.text(
        5.0,
        2.65,
        "[À générer après collecte des données]",
        ha="center",
        va="center",
        fontsize=12,
        color=SLATE,
        style="italic",
    )

    target = OUTPUT_DIR / filename
    fig.savefig(target, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"OK  {target.name}")


def main() -> None:
    for filename, title in PLACEHOLDERS:
        build_placeholder(filename, title)


if __name__ == "__main__":
    main()
