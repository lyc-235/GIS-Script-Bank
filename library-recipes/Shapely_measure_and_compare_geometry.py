# Purpose: Create, measure, compare and repair geometry with Shapely.
# Covers: Geometry types, length and area, multipart polygons, spatial relationships,
#         distance and buffer, overlay, geometry repair.
# Input: Sample geometry written in the script.
# Output: Results printed to the console.
# Requires: shapely

import shapely
from shapely.geometry import Point, LineString, Polygon, MultiPolygon, box

# 1. Create geometry
point = Point(1, 2)
line = LineString([(0, 0), (3, 4)])
area = box(0, 0, 20, 30)

# Display geometry types and WKT representation
print(point.geom_type, point.wkt)
print(line.geom_type, line.wkt)
print(area.geom_type, area.wkt)

# 2. Measure geometry
print("Line length:", line.length)
print("Polygon area:", area.area)
print("Polygon perimeter:", area.length)

# Get coordinates and bounds
print("Point coordinates:", point.x, point.y)
print("Line bounds:", line.bounds)

# 3. Loop through the parts of a multipart polygon
multi = MultiPolygon([
    box(0, 0, 2, 2),
    box(4, 0, 6, 2)
])

for polygon in multi.geoms:
    print("Area:", polygon.area)
    print("Exterior length:", polygon.exterior.length)

# 4. Test spatial relationships
# Points inside, on the boundary and outside the polygon
points = [
    Point(5, 15),
    Point(20, 15),
    Point(25, 15)
]

for p in points:
    print(p.wkt)
    print("Contains:", area.contains(p))
    print("Covers:", area.covers(p))
    print("Touches:", area.touches(p))
    print("Disjoint:", area.disjoint(p))

# 5. Measure distance and create a buffer
hydrant = Point(0, 0)
building = Point(3, 4)

print("Shortest distance:", hydrant.distance(building))

# Check whether the building is within 5 coordinate units
print("Within 5 units:", hydrant.distance(building) <= 5)

# Create a buffer with a radius of 5 coordinate units
# A buffer approximates a circle, so its area is slightly smaller
buffer_area = hydrant.buffer(5)
print("Buffer type:", buffer_area.geom_type)
print("Buffer area:", buffer_area.area)
print("Buffer covers building:", buffer_area.covers(building))

# 6. Overlay two polygons
a = box(0, 0, 20, 30)
b = box(10, 0, 30, 30)

intersection = a.intersection(b)  # Shared by A and B
union = a.union(b)                # A and B merged
difference = a.difference(b)      # A without B

print("Intersection:", intersection.area)
print("Union:", union.area)
print("Difference:", difference.area)

# 7. Find and repair invalid geometry
# This polygon has a self-intersecting boundary
invalid_polygon = Polygon([(0, 0), (4, 4), (0, 4), (4, 0), (0, 0)])

print("Valid:", invalid_polygon.is_valid)
print("Reason:", shapely.is_valid_reason(invalid_polygon))

fixed_polygon = shapely.make_valid(invalid_polygon)
print("Valid after repair:", fixed_polygon.is_valid)
print("Repaired type:", fixed_polygon.geom_type)
