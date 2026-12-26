# Problem: Raw coordinates cannot be opened directly as a map layer in GIS software.
# Purpose: Build a GeoJSON point feature for a bus stop and save it.
# Input: Longitude, latitude and attributes written in the script.
# Output: my_stop.json.
# Requires: json

lon = -63.58
lat = 44.65
coords = [lon, lat]
print(coords[0])
print(coords[1])
geometry = {"type": "Point", "coordinates": coords}
properties = {"name": "Main Street", "number": 120}
feature = {"type": "Feature", "geometry": geometry, "properties": properties}
print(feature["geometry"] ["coordinates"] [1])
import json
with open("my_stop.json", "w") as output:
    json.dump(feature, output)