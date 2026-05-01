"""Génère la carte des six universités publiques historiques de Madagascar.

La figure remplace l'ancien tracé schématique par un contour géographique
issu d'un GeoJSON public et des coordonnées des villes universitaires.
"""

from __future__ import annotations

import json
import math
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch


PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = PROJECT_ROOT / "figures"
DATA_DIR = PROJECT_ROOT / "data_collection"
OUT_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)

OUT_FILE = OUT_DIR / "fig_carte_madagascar.png"
CACHE_FILE = DATA_DIR / "madagascar_boundary.geojson"
GEOJSON_URL = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson"

INK = "#1B2733"
LAND = "#F3F1E8"
COAST = "#485766"
OCEAN = "#DCECF7"
GRID = "#A9B7C3"
UMG = "#C83232"
CAPITAL = "#1E5AA8"
OTHER = "#287D56"
LABEL_BG = "#FFFFFF"


UNIVERSITIES = [
    {
        "city": "Mahajanga",
        "label": "Université de Mahajanga\nUMG, terrain principal",
        "lon": 46.3167,
        "lat": -15.7167,
        "kind": "umg",
        "dx": 0.25,
        "dy": 0.16,
        "ha": "left",
    },
    {
        "city": "Antananarivo",
        "label": "Université d'Antananarivo\ncapitale",
        "lon": 47.5079,
        "lat": -18.8792,
        "kind": "capital",
        "dx": 0.28,
        "dy": -0.08,
        "ha": "left",
    },
    {
        "city": "Fianarantsoa",
        "label": "Université de Fianarantsoa",
        "lon": 47.0857,
        "lat": -21.4536,
        "kind": "other",
        "dx": 0.26,
        "dy": -0.02,
        "ha": "left",
    },
    {
        "city": "Toamasina",
        "label": "Université de Toamasina",
        "lon": 49.4023,
        "lat": -18.1492,
        "kind": "other",
        "dx": -0.22,
        "dy": 0.08,
        "ha": "right",
    },
    {
        "city": "Antsiranana",
        "label": "Université d'Antsiranana",
        "lon": 49.2917,
        "lat": -12.2787,
        "kind": "other",
        "dx": -0.18,
        "dy": 0.26,
        "ha": "right",
    },
    {
        "city": "Toliara",
        "label": "Université de Toliara",
        "lon": 43.6855,
        "lat": -23.3516,
        "kind": "other",
        "dx": 0.25,
        "dy": 0.02,
        "ha": "left",
    },
]


def count_points(geometry: dict) -> int:
    total = 0
    for polygon in iter_polygons(geometry):
        total += sum(len(ring) for ring in polygon)
    return total


def download_boundary() -> dict:
    with urllib.request.urlopen(GEOJSON_URL, timeout=30) as response:
        world = json.loads(response.read().decode("utf-8"))

    feature = None
    for candidate in world["features"]:
        props = candidate.get("properties", {})
        if props.get("ADM0_A3") == "MDG" or props.get("ISO_A3") == "MDG":
            feature = candidate
            break

    if feature is None:
        raise RuntimeError("La géométrie de Madagascar est introuvable dans le GeoJSON.")

    boundary = {"type": "FeatureCollection", "features": [feature]}
    CACHE_FILE.write_text(json.dumps(boundary), encoding="utf-8")
    return boundary


def load_boundary() -> dict:
    if CACHE_FILE.exists():
        boundary = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        if count_points(boundary["features"][0]["geometry"]) >= 500:
            return boundary
        CACHE_FILE.unlink()
    else:
        boundary = None

    if not CACHE_FILE.exists():
        return download_boundary()
    return boundary


def iter_polygons(geometry: dict):
    kind = geometry["type"]
    coordinates = geometry["coordinates"]
    if kind == "Polygon":
        yield coordinates
    elif kind == "MultiPolygon":
        yield from coordinates
    else:
        raise ValueError(f"Type de géométrie non pris en charge : {kind}")


def add_north_arrow(ax) -> None:
    ax.text(44.05, -11.65, "N", ha="center", va="bottom", fontsize=11, fontweight="bold", color=INK)
    arrow = FancyArrowPatch(
        (44.05, -12.55),
        (44.05, -11.85),
        arrowstyle="-|>",
        mutation_scale=15,
        linewidth=1.2,
        color=INK,
    )
    ax.add_patch(arrow)


def add_scale_bar(ax, *, lon: float, lat: float, km: int = 300) -> None:
    degrees_lon = km / (111.32 * math.cos(math.radians(lat)))
    ax.plot([lon, lon + degrees_lon], [lat, lat], color=INK, linewidth=2.2, solid_capstyle="butt")
    ax.plot([lon, lon], [lat - 0.05, lat + 0.05], color=INK, linewidth=1.2)
    ax.plot([lon + degrees_lon, lon + degrees_lon], [lat - 0.05, lat + 0.05], color=INK, linewidth=1.2)
    ax.text(lon + degrees_lon / 2, lat - 0.22, f"{km} km", ha="center", va="top", fontsize=8, color=INK)


def draw_map() -> Path:
    boundary = load_boundary()

    fig, ax = plt.subplots(figsize=(7.2, 9.2), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor(OCEAN)

    for feature in boundary["features"]:
        for polygon in iter_polygons(feature["geometry"]):
            exterior = polygon[0]
            xs = [point[0] for point in exterior]
            ys = [point[1] for point in exterior]
            ax.fill(xs, ys, facecolor=LAND, edgecolor=COAST, linewidth=1.25, zorder=1)
            for interior in polygon[1:]:
                ix = [point[0] for point in interior]
                iy = [point[1] for point in interior]
                ax.fill(ix, iy, facecolor=OCEAN, edgecolor=COAST, linewidth=0.6, zorder=1)

    for item in UNIVERSITIES:
        if item["kind"] == "umg":
            marker, color, size, z = "*", UMG, 270, 5
        elif item["kind"] == "capital":
            marker, color, size, z = "o", CAPITAL, 95, 4
        else:
            marker, color, size, z = "o", OTHER, 82, 4

        ax.scatter(
            item["lon"],
            item["lat"],
            s=size,
            marker=marker,
            facecolor=color,
            edgecolor="white",
            linewidth=1.25,
            zorder=z,
        )
        ax.annotate(
            item["label"],
            xy=(item["lon"], item["lat"]),
            xytext=(item["lon"] + item["dx"], item["lat"] + item["dy"]),
            ha=item["ha"],
            va="center",
            fontsize=8.4,
            color=INK,
            linespacing=1.12,
            bbox=dict(boxstyle="round,pad=0.18", facecolor=LABEL_BG, edgecolor="none", alpha=0.78),
            arrowprops=dict(arrowstyle="-", color="#6F7B86", linewidth=0.75, shrinkA=3, shrinkB=4),
            zorder=6,
        )

    ax.text(43.25, -17.25, "Canal de\nMozambique", color="#3278A7", fontsize=10, alpha=0.7, rotation=72)
    ax.text(50.55, -20.2, "Océan\nIndien", color="#3278A7", fontsize=9, alpha=0.7, style="italic", ha="right")

    add_north_arrow(ax)
    add_scale_bar(ax, lon=48.25, lat=-25.25)

    legend_items = [
        Line2D([0], [0], marker="*", color="none", markerfacecolor=UMG, markeredgecolor="white", markersize=15, label="Terrain principal : UMG"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=CAPITAL, markeredgecolor="white", markersize=9, label="Université d'Antananarivo"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=OTHER, markeredgecolor="white", markersize=9, label="Universités comparatives"),
    ]
    ax.legend(handles=legend_items, loc="lower left", frameon=True, framealpha=0.96, facecolor="white", edgecolor="#CAD2D9", fontsize=8.5)

    ax.set_xlim(42.8, 51.15)
    ax.set_ylim(-25.8, -11.5)
    ax.set_xlabel("Longitude (°E)", fontsize=9.5, color=INK)
    ax.set_ylabel("Latitude (°S)", fontsize=9.5, color=INK)
    ax.set_xticks(range(43, 52))
    ax.set_yticks(range(-26, -10, 2))
    ax.grid(True, linestyle=":", linewidth=0.6, color=GRID, alpha=0.75)
    ax.set_axisbelow(True)
    ax.set_aspect(1 / math.cos(math.radians(-18.5)))

    ax.set_title(
        "Six universités publiques historiques de Madagascar",
        fontsize=11.5,
        fontweight="bold",
        color=INK,
        pad=14,
    )
    ax.text(
        0.01,
        -0.075,
        "Fond cartographique : GeoJSON Madagascar dérivé de Natural Earth. Coordonnées : villes universitaires.",
        transform=ax.transAxes,
        fontsize=7.6,
        color="#5E6A74",
        ha="left",
        va="top",
    )

    fig.savefig(OUT_FILE, format="png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return OUT_FILE


if __name__ == "__main__":
    print(draw_map())
