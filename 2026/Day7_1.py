from functools import partial

input = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

#with open("input.txt") as f:
#   input = f.read()

locations = {}

def at(coords):
    return coords

def from_point(other_point, vector):
    coords = locations[other_point]()
    return (coords[0] + vector[0], coords[1] + vector[1])

def between(point1, point2):
    coords1 = locations[point1]()
    x1 = coords1[0]
    y1 = coords1[1]

    coords2 = locations[point2]()
    x2 = coords2[0]
    y2 = coords2[1]

    diffx = abs(x1 - x2)
    diffy = abs(y1 - y2)

    x3 = min((x1, x2)) + diffx // 2
    y3 = min((y1, y2)) + diffy // 2

    return (x3, y3)


for line in input.splitlines():
    parts = line.split(" ")
    point = parts[0]
    
    if "is at" in line:
        coords = tuple(int(c) for c in parts[-1].split(","))
        locations[point] = partial(at, coords)
    elif "from" in line:
        other_point = parts[-1]
        vector = tuple(int(c) for c in parts[2].split(","))
        locations[point] = partial(from_point, other_point, vector)
    elif "between" in line:
        point1 = parts[-3]
        point2 = parts[-1]
        locations[point] = partial(between, point1, point2)

shovel_coords = locations["SHOVEL"]()
print(','.join(str(c) for c in shovel_coords))