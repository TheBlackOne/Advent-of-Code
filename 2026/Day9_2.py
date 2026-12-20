input = """...#..
......
F...F.
L..7..
......
...#.."""

# with open("input.txt") as f:
#   input = f.read()


def invert_direction(direction):
    return tuple([e * -1 for e in direction])


directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]

trace2direction = {
    "-": sorted([(-1, 0), (1, 0)]),
    "|": sorted([(0, -1), (0, 1)]),
    "F": sorted([(0, 1), (1, 0)]),
    "7": sorted([(0, 1), (-1, 0)]),
    "L": sorted([(0, -1), (1, 0)]),
    "J": sorted([(0, -1), (-1, 0)]),
}

direction2trace = {tuple(v): k for k, v in trace2direction.items()}

accepts_connection_from = {}
for trace, directions_to in trace2direction.items():
    directions_from = tuple([invert_direction(d) for d in directions_to])
    accepts_connection_from[trace] = directions_from

trace_in2out = {}
for trace, directions in trace2direction.items():
    in_direction = invert_direction(directions[0])
    out_direction = directions[1]
    trace_in2out[(trace, in_direction)] = out_direction

    in_direction = invert_direction(directions[1])
    out_direction = directions[0]
    trace_in2out[(trace, in_direction)] = out_direction

base_print_time_lookup = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def calc_print_time(trace, x, y):
    position_factor = 1 + y + x * 1000
    return position_factor * base_print_time_lookup[trace]


def lookup_trace(connections):
    connections.sort()
    return direction2trace[tuple(connections)]


grid = []
for line in input.splitlines():
    grid.append([trace for trace in line])

len_x = len(grid[0])
len_y = len(grid)


def deduce_trace(x, y):
    must_connect = []
    can_connect = []

    for direction in directions:
        delta_x, delta_y = direction
        neighbour_x = x + delta_x
        neighbour_y = y + delta_y

        if 0 <= neighbour_x < len_x and 0 <= neighbour_y < len_y:
            neighbour_trace = grid[neighbour_y][neighbour_x]
            if neighbour_trace == "#":
                continue
            elif neighbour_trace == ".":
                can_connect.append(direction)
            else:
                if direction in accepts_connection_from[neighbour_trace]:
                    must_connect.append(direction)

    num_must_connect = len(must_connect)
    num_can_connect = len(can_connect)
    if num_must_connect == 2:
        return lookup_trace(must_connect)
    elif num_must_connect == 1 and num_can_connect == 1:
        return lookup_trace(must_connect + can_connect)
    elif num_must_connect == 0 and num_can_connect == 2:
        return lookup_trace(can_connect)
    else:
        return None


while True:
    found = False
    for y in range(len_y):
        for x in range(len_x):
            trace = grid[y][x]
            if trace == ".":
                new_trace = deduce_trace(x, y)
                if new_trace is not None:
                    grid[y][x] = new_trace
                    found = True

    if not found:
        break

# for line in grid:
#    print("".join(line))


def next_step(x, y, path):
    path.append((x, y))

    trace = grid[y][x]
    if trace not in (".", "#"):
        for direction in directions:
            delta_x, delta_y = direction
            neighbour_x = x + delta_x
            neighbour_y = y + delta_y

            if 0 <= neighbour_x < len_x and 0 <= neighbour_y < len_y:
                neighbour_trace = grid[neighbour_y][neighbour_x]
                if neighbour_trace not in (".", "#"):
                    next_step(neighbour_x, neighbour_y, path.copy())


next_step(0, 0, [])

print_time = 0
for y in range(len_y):
    for x in range(len_x):
        trace = grid[y][x]
        if trace not in (".", "#"):
            print_time += calc_print_time(trace, x, y)

print(print_time)
