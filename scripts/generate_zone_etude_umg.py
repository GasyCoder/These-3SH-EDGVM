"""Génère une carte de zone d'étude centrée sur l'UMG.

La figure est originale : elle utilise le fond Natural Earth déjà mis en cache
dans data_collection/madagascar_boundary.geojson et des coordonnées indicatives
issues du terrain UMG et de la description géographique du campus Ambondrona.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data_collection"
OUT_DIR = PROJECT_ROOT / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

CACHE_FILE = DATA_DIR / "madagascar_boundary.geojson"
OUT_FILE = OUT_DIR / "fig_zone_etude_umg.png"

INK = "#17212B"
LAND = "#F4F1E8"
OCEAN = "#DDECF5"
COAST = "#4F6070"
GRID = "#A8B6C3"
UMG_RED = "#C93333"
ADMIN_BLUE = "#245B9D"
CAMPUS_GREEN = "#2D7A51"
MAHAJANGA_ORANGE = "#D28B2A"
LABEL_BG = "#FFFFFF"

MAHAJANGA = {"lon": 46.3167, "lat": -15.7167}
KAKAL = {"lon": 46.3160, "lat": -15.7165}
AMBONDRONA = {"lon": 46.3453, "lat": -15.7033}

# Coordonnées de la ville indiquées dans le document de terrain consulté.
MAHAJANGA_BBOX = {
    "lon_min": 46.3061,
    "lon_max": 46.3686,
    "lat_min": -15.7227,
    "lat_max": -15.6574,
}


def iter_polygons(geometry: dict):
    kind = geometry["type"]
    coordinates = geometry["coordinates"]
    if kind == "Polygon":
        yield coordinates
    elif kind == "MultiPolygon":
        yield from coordinates
    else:
        raise ValueError(f"Type de géométrie non pris en charge : {kind}")


def load_boundary() -> dict:
    if not CACHE_FILE.exists():
        raise FileNotFoundError(
            f"{CACHE_FILE} est introuvable. Exécuter d'abord scripts/generate_carte_madagascar.py."
        )
    return json.loads(CACHE_FILE.read_text(encoding="utf-8"))


def draw_boundary(ax, boundary: dict, *, linewidth: float = 1.0) -> None:
    for feature in boundary["features"]:
        for polygon in iter_polygons(feature["geometry"]):
            exterior = polygon[0]
            xs = [point[0] for point in exterior]
            ys = [point[1] for point in exterior]
            ax.fill(xs, ys, facecolor=LAND, edgecolor=COAST, linewidth=linewidth, zorder=1)
            for interior in polygon[1:]:
                ix = [point[0] for point in interior]
                iy = [point[1] for point in interior]
                ax.fill(ix, iy, facecolor=OCEAN, edgecolor=COAST, linewidth=0.45, zorder=1)


def add_north_arrow(ax, x: float, y: float, height: float) -> None:
    ax.text(x, y + height * 0.10, "N", ha="center", va="bottom", fontsize=10, fontweight="bold", color=INK)
    arrow = FancyArrowPatch(
        (x, y - height * 0.42),
        (x, y + height * 0.02),
        arrowstyle="-|>",
        mutation_scale=14,
        linewidth=1.15,
        color=INK,
        zorder=10,
    )
    ax.add_patch(arrow)


def add_scale_bar(ax, *, lon: float, lat: float, km: int) -> None:
    degrees_lon = km / (111.32 * math.cos(math.radians(lat)))
    ax.plot([lon, lon + degrees_lon], [lat, lat], color=INK, linewidth=2.0, solid_capstyle="butt", zorder=10)
    ax.plot([lon, lon], [lat - 0.0015, lat + 0.0015], color=INK, linewidth=1.1, zorder=10)
    ax.plot([lon + degrees_lon, lon + degrees_lon], [lat - 0.0015, lat + 0.0015], color=INK, linewidth=1.1, zorder=10)
    ax.text(lon + degrees_lon / 2, lat - 0.004, f"{km} km", ha="center", va="top", fontsize=8.2, color=INK)


def annotate_point(ax, lon: float, lat: float, text: str, color: str, dx: float, dy: float, *, marker: str = "o") -> None:
    ax.scatter(lon, lat, s=95, marker=marker, facecolor=color, edgecolor="white", linewidth=1.2, zorder=8)
    ax.annotate(
        text,
        xy=(lon, lat),
        xytext=(lon + dx, lat + dy),
        ha="left" if dx >= 0 else "right",
        va="center",
        fontsize=8.2,
        color=INK,
        linespacing=1.12,
        bbox=dict(boxstyle="round,pad=0.22", facecolor=LABEL_BG, edgecolor="#D4DCE3", linewidth=0.6, alpha=0.96),
        arrowprops=dict(arrowstyle="-", color="#66717C", linewidth=0.75, shrinkA=3, shrinkB=4),
        zorder=9,
    )


def draw_zone_map() -> Path:
    boundary = load_boundary()

    fig = plt.figure(figsize=(11.2, 6.6), dpi=300)
    fig.patch.set_facecolor("white")
    grid = fig.add_gridspec(1, 2, width_ratios=[1.02, 1.25], wspace=0.10)
    ax_country = fig.add_subplot(grid[0, 0])
    ax_city = fig.add_subplot(grid[0, 1])

    for ax in (ax_country, ax_city):
        ax.set_facecolor(OCEAN)
        ax.grid(True, linestyle=":", linewidth=0.55, color=GRID, alpha=0.70)
        ax.set_axisbelow(True)
        ax.tick_params(labelsize=8.2, colors="#4D5A66")
        for spine in ax.spines.values():
            spine.set_edgecolor("#CBD4DC")

    draw_boundary(ax_country, boundary, linewidth=1.0)
    ax_country.scatter(
        MAHAJANGA["lon"],
        MAHAJANGA["lat"],
        s=220,
        marker="*",
        facecolor=UMG_RED,
        edgecolor="white",
        linewidth=1.1,
        zorder=6,
    )
    ax_country.annotate(
        "Mahajanga\nUMG",
        xy=(MAHAJANGA["lon"], MAHAJANGA["lat"]),
        xytext=(46.80, -15.35),
        ha="left",
        va="center",
        fontsize=8.8,
        color=INK,
        bbox=dict(boxstyle="round,pad=0.22", facecolor=LABEL_BG, edgecolor="#D4DCE3", linewidth=0.6, alpha=0.96),
        arrowprops=dict(arrowstyle="-", color="#66717C", linewidth=0.8),
        zorder=7,
    )
    ax_country.add_patch(
        Rectangle(
            (45.7, -16.25),
            1.45,
            1.05,
            fill=False,
            edgecolor=UMG_RED,
            linewidth=1.25,
            linestyle="--",
            zorder=5,
        )
    )
    ax_country.text(43.25, -17.2, "Canal de\nMozambique", color="#3278A7", fontsize=9.5, alpha=0.75, rotation=72)
    ax_country.text(50.58, -20.25, "Océan Indien", color="#3278A7", fontsize=9, alpha=0.75, style="italic", ha="right")
    add_north_arrow(ax_country, 44.05, -11.9, 1.2)
    ax_country.set_xlim(42.8, 51.1)
    ax_country.set_ylim(-25.8, -11.5)
    ax_country.set_aspect(1 / math.cos(math.radians(-18.5)))
    ax_country.set_title("Madagascar : localisation de Mahajanga", fontsize=11.2, fontweight="bold", color=INK, pad=10)
    ax_country.set_xlabel("Longitude (°E)", fontsize=8.8, color=INK)
    ax_country.set_ylabel("Latitude (°S)", fontsize=8.8, color=INK)

    # Zoom schématique sur Mahajanga I. Le cadre reprend les limites géographiques
    # de la ville citées dans le document de terrain consulté.
    lon_min = MAHAJANGA_BBOX["lon_min"] - 0.006
    lon_max = MAHAJANGA_BBOX["lon_max"] + 0.006
    lat_min = MAHAJANGA_BBOX["lat_min"] - 0.010
    lat_max = MAHAJANGA_BBOX["lat_max"] + 0.008
    ax_city.set_xlim(lon_min, lon_max)
    ax_city.set_ylim(lat_min, lat_max)
    ax_city.set_aspect(1 / math.cos(math.radians(-15.7)))
    ax_city.set_title("Zone d'étude UMG : Mahajanga Be et campus Ambondrona", fontsize=11.2, fontweight="bold", color=INK, pad=10)
    ax_city.set_xlabel("Longitude (°E)", fontsize=8.8, color=INK)
    ax_city.set_ylabel("Latitude (°S)", fontsize=8.8, color=INK)

    # Représentation volontairement schématique : la thèse porte sur les circuits
    # de gestion entre pôles, pas sur un relevé cadastral.
    city_rect = Rectangle(
        (MAHAJANGA_BBOX["lon_min"], MAHAJANGA_BBOX["lat_min"]),
        MAHAJANGA_BBOX["lon_max"] - MAHAJANGA_BBOX["lon_min"],
        MAHAJANGA_BBOX["lat_max"] - MAHAJANGA_BBOX["lat_min"],
        facecolor="#F7F1DF",
        edgecolor=MAHAJANGA_ORANGE,
        linewidth=1.2,
        alpha=0.62,
        zorder=2,
    )
    ax_city.add_patch(city_rect)
    ax_city.text(
        MAHAJANGA_BBOX["lon_min"] + 0.003,
        MAHAJANGA_BBOX["lat_max"] - 0.006,
        "Commune urbaine de Mahajanga I",
        fontsize=8.5,
        color="#6B4B16",
        fontweight="bold",
        zorder=4,
    )
    ax_city.text(lon_min + 0.002, lat_min + 0.012, "Canal de Mozambique", color="#3278A7", fontsize=9, alpha=0.72, rotation=88)
    ax_city.text(46.333, -15.677, "vers Amborovy", color="#6B7580", fontsize=7.5, alpha=0.75)
    ax_city.text(46.351, -15.724, "vers Antanimalandy", color="#6B7580", fontsize=7.5, alpha=0.75)

    ax_city.plot(
        [KAKAL["lon"], AMBONDRONA["lon"]],
        [KAKAL["lat"], AMBONDRONA["lat"]],
        color="#686F76",
        linewidth=1.15,
        linestyle=(0, (4, 3)),
        zorder=5,
    )
    mid_lon = (KAKAL["lon"] + AMBONDRONA["lon"]) / 2
    mid_lat = (KAKAL["lat"] + AMBONDRONA["lat"]) / 2
    ax_city.text(mid_lon + 0.001, mid_lat - 0.005, "circulation des dossiers\net coordination numérique", fontsize=7.6, color="#4C545C")

    annotate_point(
        ax_city,
        KAKAL["lon"],
        KAKAL["lat"],
        "Pôle administratif\nMahajanga Be / Kakal",
        ADMIN_BLUE,
        0.010,
        -0.004,
    )
    annotate_point(
        ax_city,
        AMBONDRONA["lon"],
        AMBONDRONA["lat"],
        "Campus Ambondrona\npôle pédagogique",
        CAMPUS_GREEN,
        0.008,
        0.007,
        marker="s",
    )
    add_north_arrow(ax_city, lon_max - 0.010, lat_max - 0.010, 0.018)
    add_scale_bar(ax_city, lon=lon_max - 0.031, lat=lat_min + 0.008, km=2)

    fig.suptitle(
        "Carte 1 : Zone d'étude de l'Université de Mahajanga",
        fontsize=13.2,
        fontweight="bold",
        color=INK,
        y=0.985,
    )
    fig.text(
        0.015,
        0.012,
        "Source : fond Natural Earth ; coordonnées Mahajanga/Ambondrona issues des documents de terrain UMG. Localisation du pôle Kakal indicative.",
        fontsize=7.6,
        color="#59636E",
    )
    fig.savefig(OUT_FILE, format="png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return OUT_FILE


if __name__ == "__main__":
    print(draw_zone_map())
