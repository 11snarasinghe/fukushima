"""Locator map for the website (Home and Background pages).

Three panels: Japan with Fukushima Prefecture shaded; the prefecture with the
plant marked; the coast around the plant with the 20 km near-zone boundary and the
80 km study area. Black outlines on white, the plant as a red star.

Boundaries: GADM 4.1 (GADM, 2022), downloaded at run time.
Requires: geopandas, matplotlib, shapely, pyproj.
Output: figures/locator_map.png
"""
from pathlib import Path

import geopandas as gpd
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
from shapely.geometry import Point

GADM = "https://geodata.ucdavis.edu/gadm/gadm4.1/json/gadm41_JPN_1.json"
PLANT = (141.0328, 37.4211)  # Fukushima Daiichi Nuclear Power Plant, lon/lat
RED, YELLOW, GREY = "#D6453D", "#FFF04A", "#4A4A4A"
HALO = [pe.withStroke(linewidth=4, foreground="white")]

prefs = gpd.read_file(GADM)
fuku = prefs[prefs["NAME_1"] == "Fukushima"]

plant = gpd.GeoSeries([Point(PLANT)], crs="EPSG:4326")
plant_m = plant.to_crs("EPSG:6677")  # Japan Plane Rectangular CS IX, metres
rings = gpd.GeoSeries(
    [plant_m.buffer(20_000).iloc[0], plant_m.buffer(80_000).iloc[0]], crs="EPSG:6677"
).to_crs("EPSG:4326")

fig, axes = plt.subplots(
    1, 3, figsize=(14, 5.5), facecolor="white", gridspec_kw={"width_ratios": [1.25, 1, 1]}
)

# Panel 1: Japan
ax = axes[0]
prefs.boundary.plot(ax=ax, color="black", linewidth=0.3)
fuku.plot(ax=ax, color=YELLOW, edgecolor="black", linewidth=0.7)
ax.set_xlim(128.5, 146); ax.set_ylim(30.5, 45.8)
ax.set_title("Japan", loc="left", fontsize=12)

# Panel 2: Fukushima Prefecture
ax = axes[1]
fuku.plot(ax=ax, color="white", edgecolor="black", linewidth=0.9)
plant.plot(ax=ax, marker="*", color=RED, markersize=240, zorder=3)
ax.set_title("Fukushima Prefecture", loc="left", fontsize=12)

# Panel 3: the plant and the study area
ax = axes[2]
fuku.plot(ax=ax, color="white", edgecolor="black", linewidth=0.9)
rings.boundary.plot(ax=ax, color="black", linewidth=1, linestyle="--")
plant.plot(ax=ax, marker="*", color=RED, markersize=280, zorder=3)
lon, lat = PLANT
ax.set_xlim(lon - 1.15, lon + 0.45); ax.set_ylim(lat - 0.85, lat + 0.85)
# 20 km ring top is about 0.18 degrees north of the plant; label just outside it
ax.text(lon, lat + 0.215, "20 km", ha="center", va="bottom", fontsize=10, path_effects=HALO)
ax.text(lon - 0.45, lat + 0.74, "80 km", ha="center", va="bottom", fontsize=10, path_effects=HALO)
ax.text(lon - 0.06, lat, "The Plant", ha="right", va="center", fontsize=10,
        path_effects=HALO, zorder=4)
ax.set_title("The plant and our study area", loc="left", fontsize=12)
ax.text(0, -0.04, "Boundaries: GADM 4.1", transform=ax.transAxes, fontsize=8, color=GREY)

for ax in axes:
    ax.set_axis_off()

Path("figures").mkdir(exist_ok=True)
plt.savefig("figures/locator_map.png", dpi=200, bbox_inches="tight")
print("saved figures/locator_map.png")
