# Problem: Longitude and latitude are in degrees, which do not suit measurements in metres.
# Purpose: Reproject a bus stop from GeoJSON to UTM Zone 20N (EPSG:32620).
# Input: my_stop.json (created by convert_stop_coordinates_to_geojson.py).
# Output: my_stop_utm20.gpkg, layer stops.
# Requires: geopandas

#############################################
##from pyproj import CRS, Transformer
##source_crs = CRS.from_epsg(4326)  # WGS84
##map_crs = CRS.from_epsg(32620)  # UTM zone 20N
##project = Transformer.from_crs(
##    source_crs, 
##    map_crs, 
##    always_xy=True)
##east, north = project.transform(-63.58, 44.65)
##print(map_crs.name)
##print(round(east, 2), round(north, 2))
##############################################

import geopandas as gpd
##print(gpd.__version__)
stops = gpd.read_file("my_stop.json")
print(stops)
print(stops.crs)

new_stops = stops.to_crs(epsg=32620)
print(new_stops)

new_stops.to_file("my_stop_utm20.gpkg", layer="stops", driver="GPKG")
print(new_stops.crs)