# Purpose: Read vector layers with Fiona and write a new layer with an extra field.
# Covers: List layers, read schema and CRS, loop through features, extend a schema,
#         write a GeoPackage, verify the output.
# Input: mini.gpkg, layer zones, in a projected CRS in metres.
# Output: zones_fiona.gpkg, layer zones_with_area, with an area_m2 field.
# Requires: fiona, shapely

import fiona
from shapely.geometry import shape
from pathlib import Path

# 1. Define file paths
root = Path(__file__).resolve().parent

file = root / "mini.gpkg"
output = root / "zones_fiona.gpkg"


# 2. List all layers
layers = fiona.listlayers(str(file))

for layer in layers:
    print(layer)


# 3. Read layer metadata and features
with fiona.open(str(file), layer="zones") as source:

    print("Schema:", source.schema)
    print("CRS:", source.crs)
    print("Bounds:", source.bounds)
    print("Feature count:", len(source))

    for feature in source:

        properties = dict(feature["properties"])
        geometry = shape(feature["geometry"])

        print(properties)
        print(geometry.area)
        print(geometry.wkt)


# 4. Read, calculate and write
with fiona.open(str(file), layer="zones") as source:

    # Check coordinate units
    if not source.crs.is_projected or source.crs.linear_units_factor[1] != 1.0:
        raise ValueError("A projected CRS in metres is required.")

    # Copy the original schema
    schema = {
        "geometry": source.schema["geometry"],
        "properties": dict(source.schema["properties"])
    }

    # Add a new field
    schema["properties"]["area_m2"] = "float"

    # Create a new layer
    with fiona.open(
        str(output),
        "w",
        driver="GPKG",
        layer="zones_with_area",
        schema=schema,
        crs=source.crs
    ) as dest:

        for feature in source:

            # Convert geometry
            geometry = shape(feature["geometry"])

            # Copy attributes
            properties = dict(feature["properties"])

            # Calculate area
            properties["area_m2"] = geometry.area

            # Build a new feature
            record = {
                "geometry": feature["geometry"],
                "properties": properties
            }

            # Write the feature
            dest.write(record)


# 5. Verify the output
with fiona.open(str(output), layer="zones_with_area") as result:

    print("Schema:", result.schema)
    print("CRS:", result.crs)
    print("Feature count:", len(result))

    for feature in result:

        properties = dict(feature["properties"])

        print(properties["zone"], properties["area_m2"])


print("Saved to:", output)