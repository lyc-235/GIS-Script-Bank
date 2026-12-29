from cogsvectorio.geopackage import Dataset, LayerReader
from numpy import record
import shapely
print("ok")
from pathlib import Path
file = Path(__file__).resolve().parent/"mini.gpkg"
dataset = Dataset()
dataset.connection = str(file)
for layer in dataset.feature_layers:
    print(layer,layer["layer_name"])

with LayerReader.open(str(file), "zones") as zones:
    for feature in zones:
        print(feature.properties)
        print(feature.properties["zone"])
    polygon =shapely.from_wkb(feature.wkb)
    print(polygon.area)
    print(polygon.length)
    print(polygon.wkt)



