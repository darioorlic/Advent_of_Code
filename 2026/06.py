import networkx
inp = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''
with open('2026/06_in.txt') as f:
    inp = f.read()
inp = inp.splitlines()

connections = {}
for line in inp:
    key, val = line.split('-')
    connections[int(key)] = [int(el) for el in val.split(',')]

# Construct graph
graph = networkx.Graph()
for node in connections.keys():
    graph.add_node(node)
for node, conns in connections.items():
    [graph.add_edge(node, dest) for dest in conns]

square_vertices = []
for node in graph.nodes:
    if len(graph[node]) == 2: square_vertices.append(node)

def get_dist_from_vertex(node:int, vertices:list[int], graph:networkx.Graph) -> int:
    distances = []
    for vertex in vertices:
        distances.append(int(networkx.shortest_path_length(graph, node, vertex)))
    return min(distances)

dist_from_vertex = []
for node in graph.nodes:
    dist_from_vertex.append((node, get_dist_from_vertex(node, square_vertices, graph)))

dist_from_vertex.sort(key=lambda x: x[1], reverse=True)
print('Part 1:', dist_from_vertex[0][0])