# Purpose: Identify municipal assets outside management.
# Input: Asset points and management zone polygons.
# Output: A spatial layer containing unmatched assets.

import geopandas as gpd
from pathlib import Path

# Define the working directory
root = Path(__file__).resolve().parent  

# Define the input Geopackage
file = root / "day05_zones.gpkg"

# Read the municipal asset layer
assets = gpd.read_file(file,layer="assets")

# Read the municipal zone layer
zones = gpd.read_file(file, layer= "zones")

# Check the coordinate reference systes
print(assets.crs)
print(zones.crs)

# Match each asset to its management zones
matches = assets.sjoin(
    zones,
    how="left",
    predicate="covered_by"
)

# Identify assets without a matching zone
condition = matches["index_right"].isna()  

# Select unmatched assets
outside = matches[condition]

# Display the assets requring maunal review
print(outside[["asset_id", "geometry"]])

# Define the output Geopackage
output = root / "outside_assets.gpkg"

# Export the selected asset as a new spatial layer
outside[["asset_id", "geometry"]].to_file(
    output,
    layer ="outside_assets",
    driver="GPKG",
    index=False
)

# Display the output file Location
print("Save to:", output)
    
