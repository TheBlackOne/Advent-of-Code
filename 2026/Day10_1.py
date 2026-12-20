from pathfinding.core.grid import Grid
from pathfinding.finder.a_star import AStarFinder
import math

input = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""

#with open("input.txt") as f:
#   input = f.read()

num_instructions = []

regions = input.split("\n\n")
for region in regions:
    matrix = []
    starts = []
    ends = []
    region_instructions = 0

    for y, line in enumerate(region.splitlines()):
        matrix_line = []
        for x, field in enumerate(line):
            if field == "#":
                matrix_line.append(0)
            else:
                matrix_line.append(1)

            if field == "@":
                starts.append((x, y))
            elif field == "S":
                ends.append((x, y))
        matrix.append(matrix_line)

    grid = Grid(matrix=matrix)
    for start, end in zip(starts, ends):
        start = grid.node(start[0], start[1])
        end = grid.node(end[0], end[1])
        finder = AStarFinder()
        path, _ = finder.find_path(start, end, grid)
        region_instructions += len(path) - 1
    num_instructions.append(region_instructions)

total_instructions = math.prod(num_instructions)
print(total_instructions)
