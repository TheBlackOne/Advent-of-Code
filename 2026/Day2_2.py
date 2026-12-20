import itertools
from collections import Counter

input = """rybryb"""

#with open("input.txt") as f:
#   input = f.read()

colors = "roygbv"
color_combinations = list(itertools.product(list(colors), list(colors)))
distances = {}

colors_chained = list(colors + colors)

for color1, color2 in color_combinations:
    index1 = colors_chained.index(color1)
    index2 = colors_chained.index(color2, index1 + 1)
    distance = index2 - index1

    distances[(color1, color2)] = distance

input = list(input)

color_counter = Counter(input)

new_program = ""

# start at red, and walk backwards from there through the list: red, violet, blue etc.
for i in range(0, -(len(colors)), -1):
    color = colors[i]
    if color in color_counter:
        new_program += color * color_counter[color]


current_color = "r"
total_distance = 0
for next_color in new_program:
    total_distance += distances[(current_color, next_color)]
    current_color = next_color

print(total_distance)