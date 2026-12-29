# Import Geopandas for spatial data processing
import geopandas as gpd

#Import Path for file path management
from pathlib import Path

# Locate the folder containing this Python Script
root = Path(__file__).resolve().parent

# Define the input Geopackage file
file = root / "day05_zones.gpkg"

# Display the input file path
print(file)

# Read the municipal asset point layer
assets = gpd.read_file(file, layer="assets")

# Read the management zone polygon layer
zones = gpd.read_file(file, layer="zones")

# Display both spatial tables
print(assets)
print(zones)

# Check the object type of the asset table
print(type(assets))

# Check the object type of the geometry colum
print(type(assets.geometry))

# Check the object type of a regular attribute column
print(type(assets["asset_id"]))

# Display the first five spatial records
print(assets.head())

# Display the field names
print(assets.columns)

# Display the number of rows and columns
print(assets.shape)

# Display the data type of each field
print(assets.dtypes)

# Display the geometry types
print(assets.geom_type)

# Display the coordinate reference system
print(assets.crs)

# Display the complete spatial extent
print(assets.total_bounds)

# Select the asset with the identifier P02
select = assets[assets["asset_id"] =="P02"]

# Display the selected spatial record
print(select)

# Calculate the area of evey polygon
print(zones.geometry.area)

# Create a new field containing polygon areas
zones["area_m2"] = zones.geometry.area

# Display the zone names and calculate areas
print(zones[["zone", "area_m2"]])

# Calculate the perimeter of each polygon
zones["perimeter_m"] = zones.geometry.length

# Display the calculated geometric attributes
print(zones[["zone", "area_m2", "perimeter_m"]])

# Extract the X coordinate of each asset point
assets["easting"] = assets.geometry.x

# Extract the Y coordinate of each asset point
assets["northing"] = assets.geometry.y

# Display asset identifiers and coordinates
print(assets[["asset_id", "easting", "northing"]])

# Display the coordinate reference system
print(assets.crs)

# Display the full CRS name
print(assets.crs.name)

# Display the EPSG identifier
print(assets.crs.to_epsg)

# Check whether the CRS is Projected
print(assets.crs.is_projected)

# Display the coordinate unit
print(assets.crs.axis_info[0].unit_name)

# Check the object type of the coordinate reference system
print(type(assets.crs))

# Convert all asset geometries to WGS84 geographic coordinates
assets_wgs84 = assets.to_crs(epsg=4326)

# Display the new coordinate reference system
print(assets_wgs84.crs)

# Compare stored coordinate attributes with transformed geometries
print(assets_wgs84[["asset_id", "easting", "northing", "geometry"]])

# Extract longitude from the transformed point geometries
assets_wgs84["longitude"] = assets_wgs84.geometry.x

# Extract latitude from the transformed point geometries
assets_wgs84["latitude"] = assets_wgs84.geometry.y

# Display the geographic coordinates
print(assets_wgs84[["asset_id", "longitude", "latitude"]])

# Create a five-metre buffer around each mucicipal asset
buffers = assets.geometry.buffer(5)

# Display the buffer geometries
print(buffers)

# Display the geometry types
print(buffers.geom_type)

# Calculate the area of each buffer
print(buffers.area)

# Create a copy of the original asset table
buffer_layer = assets.copy()

# Replace the point geometries with buffer polygons
buffer_layer["geometry"] = assets.geometry.buffer(5)

# Calculate the area of each buffer polygon
buffer_layer["area_m2"] = buffer_layer.geometry.area

# Display the buffer attributes
print(buffer_layer[["asset_id", "area_m2"]])

# Define the output GeoPackage path
buffer_output = root / "asset_buffers.gpkg"

# Export the buffer polygons as a new spatial layer
buffer_layer.to_file(
    buffer_output,
    layer="asset_buffers",
    driver="GPKG",
    index=False
)

# Display the output file location
print("Saved to:", buffer_output)

# Reload the original point and polygon layers
assets = gpd.read_file(file, layer="assets")
zones = gpd.read_file(file, layer="zones")

# Check the CRS of both input layers
print(assets.crs)
print(zones.crs)

# Join assets to zones using strict interior membership
result = assets.sjoin(
    zones,
    how="left",
    predicate="within"
)

# Display the asset identifiers and matched zones
print(result[["asset_id", "zone"]])

# Join assets to zones and include boundary matches
matches = assets.sjoin(
    zones,
    how="left",
    predicate="covered_by"
)

# Display the spatial join results
print(matches[["asset_id", "zone"]])

# Count matched zone names for each asset
match_count = matches.groupby("asset_id")["zone"].count()

# Display the number of zone matches
print(match_count)