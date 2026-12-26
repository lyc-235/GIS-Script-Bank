# Problem: Several bus stops in degrees need projected coordinates in metres.
# Purpose: Convert bus stop coordinates from WGS84 to UTM Zone 20N.
# Input: Three bus stops with longitude and latitude.
# Output: Projected coordinates in metres.
# Requires: pyproj

from pyproj import CRS, Transformer

# Define the original geographic coordinate reference system
source_crs = CRS.from_epsg(4326)

# Define the target projected coordinate reference system
target_crs = CRS.from_epsg(32620)

# Create a reusable coordinate transformer
project = Transformer.from_crs(
    source_crs,
    target_crs,
    always_xy=True
)

# Prepare the sample bus stop records
stops = [
    ("P01", -63.580, 44.650),
    ("P02", -63.579, 44.650),
    ("P03", -63.578, 44.650)
]

# Display the source and target CRS names
print("Source CRS", source_crs.name)
print("Target CRS", target_crs.name)

# Process each bus stop and convert longitude and latitude to projected coordinates
for name, longitude, latitude in stops:
    east, north = project.transform(longitude, latitude)
    print(name, round(east,2), round(north,2))
