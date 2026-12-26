# Purpose: Inspect coordinate reference systems and transform coordinates with pyproj.
# Covers: CRS properties, forward and reverse transformation, transformation accuracy,
#         geodesic distance.
# Input: EPSG codes and sample coordinates written in the script.
# Output: Results printed to the console.
# Requires: pyproj

from pyproj import CRS, Geod, Transformer
from pyproj.transformer import TransformerGroup

# 1. Create CRS objects from EPSG identifiers
source_crs = CRS.from_epsg(8252)  # Geographic
target_crs = CRS.from_epsg(8083)  # Projected

# 2. Inspect CRS properties
print("Source CRS:", source_crs.name)
print("Target CRS:", target_crs.name)
print("Datum:", target_crs.datum)
print("EPSG:", target_crs.to_epsg())
print("Geographic:", target_crs.is_geographic)
print("Projected:", target_crs.is_projected)

# Display the coordinate axes and their units
print("Axis information:", target_crs.axis_info)
print("Source unit:", source_crs.axis_info[0].unit_name)
print("Target unit:", target_crs.axis_info[0].unit_name)

# Get the geographic CRS that the projected CRS is based on
base_crs = target_crs.geodetic_crs
print("Base CRS:", base_crs.name)
print("Base EPSG:", base_crs.to_epsg())

# Display the complete CRS definition in readable WKT format
print(target_crs.to_wkt(pretty=True))

# 3. Convert geographic coordinates to projected coordinates
# always_xy=True keeps the order as longitude, latitude
project = Transformer.from_crs(
    source_crs,
    target_crs,
    always_xy=True
)

longitude = -63.55939
latitude = 44.64112

east, north = project.transform(longitude, latitude)
print("Easting:", round(east, 2))
print("Northing:", round(north, 2))

# 4. Convert projected coordinates back to geographic coordinates
reverse_project = Transformer.from_crs(
    target_crs,
    source_crs,
    always_xy=True
)

lon, lat = reverse_project.transform(east, north)
print("Longitude:", round(lon, 5))
print("Latitude:", round(lat, 5))

# 5. Compare the available transformations between two CRSs
choices = TransformerGroup(
    CRS.from_epsg(22720),
    CRS.from_epsg(2220),
    always_xy=True
)

# Check whether the most accurate operation can be used on this computer
print("Best available:", choices.best_available)
print("Available operations:", len(choices.transformers))

for operation in choices.transformers:

    # Display the method and its stated accuracy in metres
    print("Description:", operation.description)
    print("Accuracy:", operation.accuracy)

    # Transform the same reference point with each operation
    east, north = operation.transform(717057.274, 5115768.931)
    print("Easting:", round(east, 3))
    print("Northing:", round(north, 3))

# 6. Calculate the geodesic distance between two locations
geod = Geod(ellps="WGS84")

lon1, lat1 = -63.58, 44.65
lon2, lat2 = -63.57, 44.65

azimuth1, azimuth2, distance = geod.inv(
    lon1, lat1,
    lon2, lat2
)
print("Distance in metres:", round(distance, 2))
