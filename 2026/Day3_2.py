from itertools import combinations

input = """.#...
....#
.....
#....
...#."""

tree_coords = set()

#with open("input.txt") as f:
#   input = f.read()

for y, line in enumerate(input.splitlines()):
    for x, field in enumerate(line):
        if field == "#":
            tree_coords.add ((x, y))

squares_found = set()

for corner, adjacent_corner in combinations(tree_coords, 2):
    adjacent_corner_distance = tuple(map(lambda e1, e2: e2 - e1, corner, adjacent_corner))

    dx, dy = adjacent_corner_distance
    other_corner_distance = (-dy, dx)

    other_corner = tuple(map(lambda e1, e2: e1 + e2, corner, other_corner_distance))

    if other_corner in tree_coords:
        diagonal_corner_distance = tuple(map(lambda e1, e2: e1 + e2, adjacent_corner_distance, other_corner_distance))
        diagonal_corner = tuple(map(lambda e1, e2: e1 + e2, corner, diagonal_corner_distance))

        if diagonal_corner in tree_coords:
            squares_found.add(tuple(sorted((corner, adjacent_corner, other_corner, diagonal_corner))))


print(len(squares_found))