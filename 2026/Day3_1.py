input = """#...#
.....
.....
.....
#...#"""

tree_coords = set()

#with open("input.txt") as f:
#   input = f.read()

for y, line in enumerate(input.splitlines()):
    for x, field in enumerate(line):
        if field == "#":
            tree_coords.add ((x, y))

max_square_size = min((len(input.splitlines()), len(input.splitlines()[0])))
squares_found = set()

for corner1 in tree_coords:
    x1, y1 = corner1
    for n in range(1, max_square_size):
        corner2 = (x1, y1 + n)
        corner3 = (x1 + n, y1)
        corner4 = (x1 + n, y1 + n)

        corners = (corner1, corner2, corner3, corner4)
        if all(corner in tree_coords for corner in corners):
            squares_found.add(tuple(sorted(corners)))


print(len(squares_found))