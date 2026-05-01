#!/usr/bin/env python3
"""Génère les figures PNG des sources récentes pour la thèse UMG.

Phase 6 — sortie : figures/fig_matrice_sources_chapitres.png,
figures/fig_priorites_sources_recentes.png, figures/fig_modele_maturite_umg.png,
figures/fig_theorie_changement_umg.png, figures/fig_ecosysteme_acteurs_umg.png,
figures/fig_sources_axes_thematiques.png.

Le script est idempotent. Il ne touche pas aux figures existantes hors de la liste ci-dessus.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = ROOT / "references" / "recentes_ref_index.json"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

PALETTE = {
    "P1": "#1c4587",
    "P2": "#1c8c5a",
    "P3": "#bf9000",
    "Non": "#990000",
}

plt.rcParams.update({
    "figure.dpi": 140,
    "savefig.dpi": 200,
    "font.family": "DejaVu Sans",
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
})


def load_index() -> list[dict]:
    with INDEX_PATH.open() as f:
        return json.load(f)["records"]


def fig_priorites(records: list[dict]) -> Path:
    """Répartition des priorités."""
    counts = Counter()
    for r in records:
        p = r.get("priority", "")
        if "P1" in p:
            counts["P1-Incontournable"] += 1
        elif "P2" in p:
            counts["P2-Important"] += 1
        elif "P3" in p:
            counts["P3-Secondaire"] += 1
        else:
            counts["Non citable / contexte"] += 1

    labels = list(counts.keys())
    values = [counts[l] for l in labels]
    colors = [PALETTE["P1"], PALETTE["P2"], PALETTE["P3"], PALETTE["Non"]]

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.barh(labels, values, color=colors[: len(labels)])
    for bar, v in zip(bars, values):
        ax.text(v + 0.4, bar.get_y() + bar.get_height() / 2, str(v), va="center", fontsize=10)
    ax.set_xlabel("Nombre d'entrées")
    ax.set_title("Répartition des priorités du corpus récent (n=93)")
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    out = FIG_DIR / "fig_priorites_sources_recentes.png"
    plt.savefig(out)
    plt.close(fig)
    return out


def fig_axes_thematiques() -> Path:
    """Volume estimé d'entrées par axe thématique (Phase 4)."""
    axes = [
        "Contexte malgache et africain",
        "Modèles et cadres DT",
        "Pédagogie numérique",
        "Administration universitaire",
        "Crise sanitaire et basculement",
        "Comparaison francophone",
        "SHS et épistémologie",
        "Liens web actualité 2025-2026",
    ]
    counts = [22, 12, 7, 7, 8, 8, 6, 14]
    fig, ax = plt.subplots(figsize=(9, 5.5))
    bars = ax.barh(axes, counts, color="#1c4587")
    for bar, v in zip(bars, counts):
        ax.text(v + 0.2, bar.get_y() + bar.get_height() / 2, str(v), va="center", fontsize=9)
    ax.set_xlabel("Nombre approximatif de sources mobilisables")
    ax.set_title("Axes thématiques du corpus récent")
    ax.invert_yaxis()
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    out = FIG_DIR / "fig_sources_axes_thematiques.png"
    plt.savefig(out)
    plt.close(fig)
    return out


def fig_matrice_sources_chapitres() -> Path:
    """Heatmap sources clés × chapitres."""
    chapters = [
        "Intro", "Ch.1", "Ch.2", "Ch.3", "Ch.4", "Ch.6", "Ch.7", "Ch.8",
        "Ch.9", "Ch.10", "Ch.11", "Ch.12", "Disc.", "Concl.",
    ]
    sources = [
        "PNUD 2025",
        "MESUPRES 2022",
        "Mission Laforgue 2011",
        "AUF PGI 2014",
        "Rakotovao 2024",
        "Andriamparany 2008",
        "Ramangason 2024",
        "Rafanomezantsoa 2024",
        "Tianarivelo 2023",
        "Mocquet 2014",
        "Mocquet 2015",
        "Gkrimpizi 2022",
        "Fernandez 2023",
        "Tomte 2019",
        "Mukul 2023",
        "Ibarra-Cisneros 2023",
        "Ruhmland 2023",
        "Aina 2010",
        "Obanya 1998",
        "Gunga 2007",
        "Becirovic 2023",
        "Bouterraka 2025",
        "Al-Qaimari 2025",
        "Dudezert 2021",
        "CAMES 2020",
        "Wearetech 2026",
        "Newsmada CNTEMAD 2026",
    ]
    # Matrix : 1 = priorité forte, 0.6 = appoint, 0 = non utilisé
    M = np.zeros((len(sources), len(chapters)))
    plan = {
        "PNUD 2025": [0, 4, 5, 12, 13],
        "MESUPRES 2022": [0, 5, 13],
        "Mission Laforgue 2011": [0, 5, 9],
        "AUF PGI 2014": [0, 5, 9, 12],
        "Rakotovao 2024": [0, 5],
        "Andriamparany 2008": [1, 5],
        "Ramangason 2024": [1, 5],
        "Rafanomezantsoa 2024": [8, 11, 13],
        "Tianarivelo 2023": [8, 11],
        "Mocquet 2014": [2, 3, 9, 11, 12, 13],
        "Mocquet 2015": [2, 9, 12],
        "Gkrimpizi 2022": [1, 2, 4, 9, 10, 12, 13],
        "Fernandez 2023": [1, 2, 4, 10, 12, 13],
        "Tomte 2019": [1, 2, 4, 12],
        "Mukul 2023": [1, 8, 12],
        "Ibarra-Cisneros 2023": [3, 9, 11, 12],
        "Ruhmland 2023": [3, 12],
        "Aina 2010": [1, 3],
        "Obanya 1998": [1, 3],
        "Gunga 2007": [1],
        "Becirovic 2023": [1, 8],
        "Bouterraka 2025": [8],
        "Al-Qaimari 2025": [1, 12],
        "Dudezert 2021": [2, 9, 12],
        "CAMES 2020": [12],
        "Wearetech 2026": [0, 12],
        "Newsmada CNTEMAD 2026": [0, 12],
    }
    appoint = {
        "MESUPRES 2022": [13],
        "Tianarivelo 2023": [11],
        "Tomte 2019": [12, 13],
        "Mukul 2023": [12],
        "Becirovic 2023": [12],
        "Bouterraka 2025": [12],
        "Dudezert 2021": [12],
    }
    src_idx = {s: i for i, s in enumerate(sources)}
    for s, cols in plan.items():
        for c in cols:
            M[src_idx[s], c] = 1.0
    for s, cols in appoint.items():
        for c in cols:
            if M[src_idx[s], c] < 0.6:
                M[src_idx[s], c] = 0.6

    fig, ax = plt.subplots(figsize=(11, 9))
    im = ax.imshow(M, cmap="Blues", vmin=0, vmax=1.05, aspect="auto")
    ax.set_xticks(range(len(chapters)))
    ax.set_xticklabels(chapters, rotation=0)
    ax.set_yticks(range(len(sources)))
    ax.set_yticklabels(sources)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M[i, j]
            if v >= 0.99:
                ax.text(j, i, "P1", ha="center", va="center", color="white", fontsize=7, fontweight="bold")
            elif v >= 0.5:
                ax.text(j, i, "P2", ha="center", va="center", color="#1c4587", fontsize=7, fontweight="bold")
    ax.set_title("Matrice sources clés × chapitres (P1 prioritaire, P2 appoint)")
    ax.set_xlabel("Chapitres")
    ax.set_ylabel("Sources")
    ax.set_xticks(np.arange(M.shape[1] + 1) - 0.5, minor=True)
    ax.set_yticks(np.arange(M.shape[0] + 1) - 0.5, minor=True)
    ax.grid(which="minor", color="#cccccc", linestyle="-", linewidth=0.4)
    ax.tick_params(which="minor", bottom=False, left=False)
    plt.tight_layout()
    out = FIG_DIR / "fig_matrice_sources_chapitres.png"
    plt.savefig(out)
    plt.close(fig)
    return out


def fig_modele_maturite() -> Path:
    """Modèle de maturité 5 niveaux."""
    levels = [
        ("1. Amorçage", "Usages dispersés"),
        ("2. Structuration", "Coordination minimale"),
        ("3. Intégration", "Processus documentés"),
        ("4. Pilotage", "Systèmes interopérables"),
        ("5. Transformation", "Pilotage par les données"),
    ]
    colors = ["#fff2cc", "#fce5cd", "#dae8fc", "#d9ead3", "#cfe2f3"]
    edge = ["#bf9000", "#b45f06", "#1c4587", "#274e13", "#0b5394"]
    fig, ax = plt.subplots(figsize=(11, 4.5))
    width = 1.6
    gap = 0.25
    for i, ((title, sub), c, e) in enumerate(zip(levels, colors, edge)):
        x = i * (width + gap)
        rect = mpatches.FancyBboxPatch(
            (x, 0.5), width, 2.0,
            boxstyle="round,pad=0.05,rounding_size=0.15",
            linewidth=1.2, edgecolor=e, facecolor=c,
        )
        ax.add_patch(rect)
        ax.text(x + width / 2, 1.9, title, ha="center", va="center", fontsize=11, fontweight="bold", color=e)
        ax.text(x + width / 2, 1.2, sub, ha="center", va="center", fontsize=9, color="#000")
        if i < len(levels) - 1:
            ax.annotate(
                "",
                xy=(x + width + gap - 0.05, 1.5),
                xytext=(x + width + 0.05, 1.5),
                arrowprops=dict(arrowstyle="->", color="#555"),
            )
    ax.set_xlim(-0.3, len(levels) * (width + gap))
    ax.set_ylim(0, 3.2)
    ax.axis("off")
    ax.set_title("Modèle de maturité numérique UMG (5 niveaux)")
    ax.text(0, 0.1, "Dimensions : pédagogie · administration · gouvernance · infrastructures · compétences · données", fontsize=8, color="#444")
    plt.tight_layout()
    out = FIG_DIR / "fig_modele_maturite_umg.png"
    plt.savefig(out)
    plt.close(fig)
    return out


def fig_theorie_changement() -> Path:
    """Théorie du changement, en 5 colonnes."""
    cols = [
        ("Intrants", ["Budget", "Infrastructure", "Plateformes", "Référentiel compétences", "Cadre MESUPRES", "Capital humain TIC"]),
        ("Activités", ["Plan stratégique 2023-2028", "Schéma directeur SI", "Formation enseignants", "Dématérialisation scolarité", "Pilotage par les données", "Support de proximité"]),
        ("Sorties", ["Comité de pilotage actif", "Modules numériques", "Dossier étudiant numérique", "Certificats numériques", "Tableaux de bord"]),
        ("Effets", ["Compétences renforcées", "Processus tracés", "Qualité pédagogique", "Confiance institutionnelle"]),
        ("Impacts", ["Massification soutenable", "Insertion accrue", "Rayonnement régional", "Souveraineté numérique"]),
    ]
    palette_col = ["#fff2cc", "#dae8fc", "#d9ead3", "#f9cb9c", "#f4cccc"]
    edge_col = ["#bf9000", "#1c4587", "#274e13", "#b45f06", "#990000"]
    fig, ax = plt.subplots(figsize=(13, 6))
    col_w = 2.4
    col_gap = 0.4
    base_y = 0.5
    for i, ((title, items), c, e) in enumerate(zip(cols, palette_col, edge_col)):
        x = i * (col_w + col_gap)
        ax.add_patch(mpatches.FancyBboxPatch((x, base_y - 0.15), col_w, 0.7, boxstyle="round,pad=0.05,rounding_size=0.1", facecolor=e, edgecolor=e))
        ax.text(x + col_w / 2, base_y + 0.2, title, ha="center", va="center", fontsize=12, fontweight="bold", color="white")
        for j, item in enumerate(items):
            y = base_y + 1.0 + j * 0.7
            ax.add_patch(mpatches.FancyBboxPatch((x + 0.05, y), col_w - 0.1, 0.55, boxstyle="round,pad=0.04,rounding_size=0.08", facecolor=c, edgecolor=e, linewidth=1.0))
            ax.text(x + col_w / 2, y + 0.27, item, ha="center", va="center", fontsize=9, color="#000")
        if i < len(cols) - 1:
            ax.annotate("", xy=(x + col_w + col_gap - 0.05, base_y + 0.2), xytext=(x + col_w + 0.05, base_y + 0.2), arrowprops=dict(arrowstyle="->", color="#555", lw=1.5))

    ax.set_xlim(-0.3, len(cols) * (col_w + col_gap))
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    ax.set_title("Théorie du changement numérique UMG (intrants → activités → sorties → effets → impacts)")
    plt.tight_layout()
    out = FIG_DIR / "fig_theorie_changement_umg.png"
    plt.savefig(out)
    plt.close(fig)
    return out


def fig_ecosysteme() -> Path:
    """Carte d'acteurs UMG."""
    fig, ax = plt.subplots(figsize=(13, 8))
    blocks = {
        "Niveau politique": [
            (1.0, 6.5, "Présidence Madagascar"),
            (3.5, 6.5, "MESUPRES"),
            (6.0, 6.5, "Ministère du Développement numérique"),
        ],
        "Niveau établissement UMG": [
            (1.0, 4.7, "Présidence UMG"),
            (3.5, 4.7, "Direction TIC UMG"),
            (6.0, 4.7, "Facultés / Écoles"),
            (8.5, 4.7, "Scolarités"),
        ],
        "Services et relais": [
            (1.0, 3.0, "Relais TIC de proximité"),
            (3.5, 3.0, "Référents pédagogiques"),
            (6.0, 3.0, "Cellule qualité"),
            (8.5, 3.0, "Cellule sécurité SI"),
        ],
        "Usagers": [
            (1.0, 1.3, "Enseignants chercheurs"),
            (3.5, 1.3, "Personnels administratifs"),
            (6.0, 1.3, "Étudiants"),
        ],
        "Partenaires": [
            (8.5, 6.5, "AUF / iRENALA"),
            (10.5, 6.5, "AFD"),
            (10.5, 5.5, "PNUD"),
            (10.5, 4.5, "Banque mondiale"),
            (10.5, 3.5, "CAMES"),
            (10.5, 2.5, "UNESCO"),
            (10.5, 1.5, "Opérateurs Telma/Orange/Airtel"),
        ],
    }
    colors = {
        "Niveau politique": ("#fff2cc", "#bf9000"),
        "Niveau établissement UMG": ("#dae8fc", "#1c4587"),
        "Services et relais": ("#d9ead3", "#274e13"),
        "Usagers": ("#f4cccc", "#990000"),
        "Partenaires": ("#e0d7f5", "#5b3aa2"),
    }

    for layer, items in blocks.items():
        face, edge = colors[layer]
        for x, y, label in items:
            w = 2.1
            h = 0.7
            ax.add_patch(mpatches.FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.04,rounding_size=0.1", facecolor=face, edgecolor=edge, linewidth=1.2))
            ax.text(x, y, label, ha="center", va="center", fontsize=8, color="#000")

    arrows = [
        ((1.0, 6.15), (1.0, 5.05)),
        ((3.5, 6.15), (3.5, 5.05)),
        ((6.0, 6.15), (3.5, 5.05)),
        ((1.0, 4.35), (1.0, 3.35)),
        ((3.5, 4.35), (3.5, 3.35)),
        ((6.0, 4.35), (6.0, 3.35)),
        ((8.5, 4.35), (8.5, 3.35)),
        ((1.0, 2.65), (1.0, 1.65)),
        ((3.5, 2.65), (3.5, 1.65)),
        ((8.5, 2.65), (6.0, 1.65)),
        ((9.6, 6.5), (4.6, 4.7)),
        ((9.6, 5.5), (3.5, 4.7)),
        ((9.6, 4.5), (6.0, 4.7)),
        ((9.6, 3.5), (3.5, 6.5)),
    ]
    for (x1, y1), (x2, y2) in arrows:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))

    ax.set_xlim(-0.2, 12.0)
    ax.set_ylim(0.5, 7.5)
    ax.axis("off")
    ax.set_title("Écosystème des acteurs de la transformation numérique de l'UMG")
    plt.tight_layout()
    out = FIG_DIR / "fig_ecosysteme_acteurs_umg.png"
    plt.savefig(out)
    plt.close(fig)
    return out


def fig_alignement_gouvernance_mocquet_umg() -> Path:
    """Cadre d'alignement gouvernance numerique UMG, inspire de Mocquet 2017.

    Quadrilatere strategie / usages / acteurs / dispositifs, avec au centre
    la fonction de coordination que Mocquet identifie comme manquante a l'UMG.
    """
    fig, ax = plt.subplots(figsize=(11, 7.5))

    poles = {
        "Stratégie": {
            "xy": (5.5, 6.4),
            "color": ("#dae8fc", "#1c4587"),
            "items": [
                "Plan stratégique 2023-2028",
                "Schéma directeur SI",
                "Indicateurs et baromètre",
                "Arbitrages investissements",
            ],
        },
        "Acteurs": {
            "xy": (1.4, 3.6),
            "color": ("#f4cccc", "#990000"),
            "items": [
                "Présidence et directions",
                "Enseignants-chercheurs",
                "Personnels administratifs",
                "Étudiants",
                "Relais TIC de proximité",
            ],
        },
        "Dispositifs": {
            "xy": (9.6, 3.6),
            "color": ("#d9ead3", "#274e13"),
            "items": [
                "ENT et plateformes pédagogiques",
                "PGI scolarité",
                "Messagerie et stockage",
                "Réseau et postes de travail",
                "Données et archives",
            ],
        },
        "Usages": {
            "xy": (5.5, 0.9),
            "color": ("#fff2cc", "#bf9000"),
            "items": [
                "Usages prescrits",
                "Usages annoncés",
                "Usages observés (bricolage)",
                "Retraits volontaires",
            ],
        },
    }

    for name, cfg in poles.items():
        x, y = cfg["xy"]
        face, edge = cfg["color"]
        w, h = 3.4, 1.9
        ax.add_patch(mpatches.FancyBboxPatch(
            (x - w / 2, y - h / 2), w, h,
            boxstyle="round,pad=0.05,rounding_size=0.18",
            facecolor=face, edgecolor=edge, linewidth=1.6,
        ))
        ax.text(x, y + h / 2 - 0.25, name, ha="center", va="center",
                fontsize=12, fontweight="bold", color=edge)
        for j, it in enumerate(cfg["items"]):
            ax.text(x, y + h / 2 - 0.6 - j * 0.27, "- " + it,
                    ha="center", va="center", fontsize=8, color="#000")

    cx, cy = 5.5, 3.6
    ax.add_patch(mpatches.FancyBboxPatch(
        (cx - 1.6, cy - 0.65), 3.2, 1.3,
        boxstyle="round,pad=0.06,rounding_size=0.18",
        facecolor="#ffffff", edgecolor="#1c4587", linewidth=2.0,
    ))
    ax.text(cx, cy + 0.30, "Gouvernance numérique",
            ha="center", va="center", fontsize=11, fontweight="bold", color="#1c4587")
    ax.text(cx, cy - 0.05, "Fonction de coordination",
            ha="center", va="center", fontsize=9, color="#1c4587")
    ax.text(cx, cy - 0.35, "(rendre visible, relier, instrumenter, institutionnaliser)",
            ha="center", va="center", fontsize=7.5, color="#444", style="italic")

    pole_anchors = {
        "Stratégie": (5.5, 5.45),
        "Acteurs": (3.10, 3.6),
        "Dispositifs": (7.90, 3.6),
        "Usages": (5.5, 1.85),
    }
    center_anchors = {
        "Stratégie": (5.5, 4.25),
        "Acteurs": (3.90, 3.6),
        "Dispositifs": (7.10, 3.6),
        "Usages": (5.5, 2.95),
    }
    for name in poles:
        x1, y1 = pole_anchors[name]
        x2, y2 = center_anchors[name]
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="<->", color="#1c4587", lw=1.4))

    ax.text(5.5, 7.45,
            "Cadre d'alignement gouvernance numérique UMG (adapté de Mocquet 2017)",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0b1f4d")
    ax.text(5.5, 0.05,
            "Lecture : la transformation numérique de l'UMG suppose un alignement explicite "
            "entre stratégie, acteurs, dispositifs et usages. La gouvernance n'est pas un "
            "service mais une fonction de coordination qui rend les usages observables et les "
            "relie aux processus institutionnels.",
            ha="center", va="center", fontsize=8, color="#333", wrap=True)

    ax.set_xlim(-0.3, 11.3)
    ax.set_ylim(-0.4, 7.9)
    ax.axis("off")
    plt.tight_layout()
    out = FIG_DIR / "fig_alignement_gouvernance_mocquet_umg.png"
    plt.savefig(out)
    plt.close(fig)
    return out


def main() -> None:
    records = load_index()
    outputs = [
        fig_priorites(records),
        fig_axes_thematiques(),
        fig_matrice_sources_chapitres(),
        fig_modele_maturite(),
        fig_theorie_changement(),
        fig_ecosysteme(),
        fig_alignement_gouvernance_mocquet_umg(),
    ]
    for p in outputs:
        print(f"OK  {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
