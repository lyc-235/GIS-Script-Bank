# Problem: Each asset needs a zone, and unclear matches need to be flagged for review.
# Purpose: Identify municipal asset locations and zone membership.
# Input: mini.gpkg containing zones and assets layers.
# Output: Asset points with zone candidates and review status.
# Requires: cogsvectorio, shapely, geopandas

import shapely
import geopandas as gpd
from pathlib import Path
from cogsvectorio.geopackage import Dataset, LayerReader

# Define input and output paths
root = Path(__file__).resolve().parent
file = root / "mini.gpkg"
output = root / "asset_zone_check.gpkg"

# Check the spatial reference of the practice layers
dataset = Dataset()
dataset.connection = str(file)

for layer in dataset.feature_layers:
    if layer["layer_name"] in ("zones", "assets"):
        print(layer["layer_name"], layer["srs_id"])

        if layer["srs_id"] != 32620:
            raise ValueError("Expected EPSG:32620 in the practice dataset.")

# Read zone geometries into a list
zones = []

with LayerReader.open(str(file), "zones") as source:
    for feature in source:

        # Decode WKB into a Shapely polygon
        polygon = shapely.from_wkb(feature.wkb)

        # Reject invalid zone geometries
        if not polygon.is_valid:
            raise ValueError("Invalid zone geometry.")

        # Store the zone name and geometry
        zones.append((feature.properties["zone"], polygon))

# Prepare a list for the processed asset records
rows = []

with LayerReader.open(str(file), "assets") as source:
    for feature in source:

        # Decode the asset point geometry
        point = shapely.from_wkb(feature.wkb)

        strict_n = 0
        candidates = []

        # Compare the asset against every zone
        for name, polygon in zones:

            # Count strict interior matches
            if polygon.contains(point):
                strict_n += 1

            # Keep all matches, including boundary matches
            if polygon.covers(point):
                candidates.append(name)

        # Assign a review status based on the matches
        if len(candidates) == 0:
            status = "OUTSIDE"

        elif len(candidates) > 1:
            status = "MULTIPLE"

        elif strict_n == 0:
            status = "BOUNDARY"

        else:
            status = "INSIDE"

        # Copy the original attributes
        row = dict(feature.properties)

        # Preserve the source feature identifier
        if "fid" in row:
            row["source_fid"] = row.pop("fid")

        # Add the spatial analysis results
        row["strict_n"] = strict_n
        row["cover_n"] = len(candidates)
        row["zone_candidates"] = ", ".join(sorted(candidates))
        row["status"] = status

        # Calculate distance to the nearest zone
        row["distance_m"] = min(
            point.distance(polygon) for name, polygon in zones
        )

        # Preserve the original point geometry
        row["geometry"] = point

        rows.append(row)

# Create a spatial table from the processed records
result = gpd.GeoDataFrame(
    rows,
    geometry="geometry",
    crs="EPSG:32620"
)

# Display the attribute table
print(result.drop(columns="geometry"))

# Export the results without modifying the original dataset
result.to_file(
    str(output),
    layer="asset_zone_check",
    driver="GPKG",
    engine="pyogrio",
    index=False
)

print("Saved to:", output)