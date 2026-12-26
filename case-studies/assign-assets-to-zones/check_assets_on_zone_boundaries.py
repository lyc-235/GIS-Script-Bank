# Problem: Assets on a zone boundary are missed when only contains is used.
# Purpose: Compare contains and covers for every asset and zone pair.
# Input: Sample box and points; mini.gpkg, layers zones and assets.
# Output: True or False results printed to the console.
# Requires: shapely, geopandas

from ast import Import

from shapely.geometry import Point, box
area = box(0,0,2,2)
print(area)

p1 = Point(1,1)
p2 = Point(2,1)
p3 = Point(3,1)

print(area.contains(p1))
print(area.contains(p2))
print(area.contains(p3))

print(area.covers(p1))
print(area.covers(p2))
print(area.covers(p3))

points = [p1, p2, p3]
for point in points:
    print(area.contains(point), area.covers(point))

import geopandas as gpd
from pathlib import Path

file = Path(__file__).resolve().parent/"mini.gpkg"

zones = gpd.read_file(file, layer="zones")
assets = gpd.read_file(file, layer="assets")

print(zones)
print(assets)

print(zones.columns)
print(assets.columns)

print(zones.crs)
print(assets.crs)

for asset_id, point in assets.geometry.items():
    for zone_id, polygon in zones.geometry.items():
        print(
            asset_id,
    zone_id,
    polygon.contains(point),
    polygon.covers(point)
        )