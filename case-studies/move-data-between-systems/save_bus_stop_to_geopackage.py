# Problem: A bus stop needs to be saved with fixed field types and a known CRS.
# Purpose: Write a bus stop to a GeoPackage with a defined schema, then verify it.
# Input: Stop coordinates and attributes written in the script.
# Output: my_bus.gpkg, layer stops.
# Requires: fiona

import fiona
from fiona.crs import CRS
from pathlib import Path

# 1. Define output path
root = Path(__file__).resolve().parent
file = root / "my_bus.gpkg"

# 2. Define the schema
schema = {
    "geometry": "Point",
    "properties": {
        "name": "str",
        "number": "int"
    }
}

# 3. Create a feature
record = {
    "geometry": {
        "type": "Point",
        "coordinates": (-63.58, 44.65)
    },
    "properties": {
        "name": "Main Street",
        "number": 120
    }
}

# 4. Write the feature into GeoPackage
with fiona.open(
    str(file),
    "w",
    driver="GPKG",
    layer="stops",
    schema=schema,
    crs=CRS.from_epsg(4326)
) as dest:

    dest.write(record)

# 5. Read and verify the output
with fiona.open(str(file), layer="stops") as source:

    print("CRS:", source.crs)

    for stop in source:
        print(stop["properties"]["name"])
        print(stop["properties"]["number"])
        print(stop["geometry"]["coordinates"])

# 6. Display the output path
print("Saved to:", file)