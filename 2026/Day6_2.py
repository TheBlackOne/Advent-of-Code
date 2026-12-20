import networkx as nx

input = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

#with open("input.txt") as f:
#   input = f.read()

G = nx.Graph()

for line in input.splitlines():
    node, connections = line.split("-")
    for connection in connections.split(","):
        G.add_edge(node, connection)

test = nx.grid_2d_graph(3, 3)

center = nx.center(G)[0]
print(center)

print(G.edges)