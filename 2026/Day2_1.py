import itertools

input = """obbvb"""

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
current_color = "r"
total_distance = 0
for next_color in input:
    total_distance += distances[(current_color, next_color)]
    current_color = next_color

print(total_distance)