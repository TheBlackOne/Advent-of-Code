from collections import Counter
import math

input = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

#with open("input.txt") as f:
#   input = f.read()

ids = [int(e) for e in input.splitlines()]

cnt = Counter(ids)
most_common = [t[0] for t in cnt.most_common()[-3:]]

answer = math.prod(most_common)

print(answer)
