import networkx as nx
from pyvis.network import Network

input = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

with open("input.txt") as f:
    input = f.read()

def between_next_point(point1, point2):
    distance = (e1 - e2 for e1, e2 in zip(point1, point2))
    return tuple(e1 + e2 for e1, e2 in zip(point1, distance))


def between(coords1, coords2):
    x1 = coords1[0]
    y1 = coords1[1]

    x2 = coords2[0]
    y2 = coords2[1]

    diffx = abs(x1 - x2)
    diffy = abs(y1 - y2)

    x3 = min((x1, x2)) + diffx // 2
    y3 = min((y1, y2)) + diffy // 2

    return (x3, y3)


G = nx.DiGraph()

for line in input.splitlines():
    parts = line.split(" ")
    point = parts[0]

    if "is at" in line:
        coords = tuple(int(c) for c in parts[-1].split(","))
        if point in G.nodes and "between" in G.nodes(data=True)[point]:
            print()
        G.add_node(point, coords=coords)

    elif "from" in line:
        other_point = parts[-1]
        vector = tuple(int(c) for c in parts[2].split(","))
        G.add_edge(point, other_point, distance=vector)

        # also add opposite relationship
        vector = (c * -1 for c in vector)
        G.add_edge(other_point, point, distance=vector)

    elif "between" in line:
        point1 = parts[-3]
        point2 = parts[-1]

        G.add_edges_from(
            [(point, point1), (point, point2), (point1, point), (point2, point)]
        )
        if "between" not in G.nodes(data=True)[point]:
            nx.set_node_attributes(G, {point: {"between": [(point1, point2)]}})
        else:
            G.nodes(data=True)[point]["between"].append((point1, point2))

while True:
    found = False
    nodes = G.nodes(data=True)

    for node, node_data in nodes:
        if "coords" not in node_data:
            for _, other_node, edge_data in G.edges(node, data=True):
                other_node_data = nodes[other_node]
                if "coords" in other_node_data and "distance" in edge_data:
                    distance = edge_data["distance"]
                    if distance is not None:
                        other_node_coords = other_node_data["coords"]
                        node_coords = tuple(map(sum, zip(other_node_coords, distance)))
                        nx.set_node_attributes(G, {node: {"coords": node_coords}})
                        found = True

    for node, node_data in nodes:
        if "between" in node_data:
            for point1, point2 in node_data["between"]:
                point1_data = nodes[point1]
                point2_data = nodes[point2]

                if "coords" not in node_data:
                    if "coords" in point1_data and "coords" in point2_data:
                        point1_coords = point1_data["coords"]
                        point2_coords = point2_data["coords"]
                        node_coords = between(point1_coords, point2_coords)
                        nx.set_node_attributes(G, {node: {"coords": node_coords}})
                        found = True
                else:
                    node_coords = node_data["coords"]

                    if "coords" in point1_data and "coords" not in point2_data:
                        point2_coords = between_next_point(node_coords, point1_data["coords"])
                        nx.set_node_attributes(G, {point2: {"coords": point2_coords}})
                        found = True
                    elif "coords" not in point1_data and "coords" in point2_data:
                        point1_coords = between_next_point(node_coords, point2_data["coords"])
                        nx.set_node_attributes(G, {point1: {"coords": point1_coords}})
                        found = True
    if not found:
        break

#print(G.nodes(data=True)["VHKWGR"])

nt = Network('1500px', '1500px')
nt.from_nx(G)
nt.show('nx.html')

with open("nodes.json", "w") as f:
  for node, data in G.nodes(data=True):
    f.write(f"{node}: {data}\n")

shovel_coords = G.nodes(data=True)["X"]["coords"]
print(",".join(str(c) for c in shovel_coords))
