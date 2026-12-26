# Problem: Several transformations can link two coordinate systems, with different accuracy.
# Purpose: Inspect coordinate systems and compare the available transformations between them.
# Input: EPSG codes and sample coordinates written in the script.
# Output: CRS details and transformation accuracy printed to the console; control_source.gpkg.
# Requires: pyproj, geopandas

from pyproj import CRS, Transformer

source_crs = CRS.from_epsg(8252)
local_map = CRS.from_epsg(8083)

print(source_crs.name)
print(local_map.name)

project = Transformer.from_crs(source_crs, local_map, always_xy=True)

east, north = project.transform(-63.58, 44.65)
print(round(east, 2), round(north, 2))

print(local_map.name)

print(local_map.datum)

print(local_map.geodetic_crs)

print(local_map.axis_info)

import geopandas as gpd

source = gpd.GeoDataFrame(
    {"id": [1]},
    geometry=gpd.points_from_xy(
        [717057.274],
        [5115768.931]
    ),
    crs="EPSG:22720"
)

source.to_file(
    "control_source.gpkg",
    driver="GPKG"
)

from pyproj.transformer import TransformerGroup
choice = TransformerGroup(22720,2220, always_xy=True)
print(choice.best_available)
for operation in choice.transformers:
    print(operation.description)
    print(operation.accuracy)
    print(operation.transform(717057.274, 5115768.931))
