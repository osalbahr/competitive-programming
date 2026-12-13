#!/usr/bin/env python3

import sys

edge_list = {}

for line in sys.stdin:
    src, dest = line.strip().split("-")
    if src not in edge_list:
        edge_list[src] = set()

    for num in dest.split(","):
        edge_list[src].add(num)

        if num not in edge_list:
            edge_list[num] = set()

        edge_list[num].add(src)

corners = set()
for node, edges in edge_list.items():
    if len(edges) == 2:
        corners.add(node)

two_adjacent_corners = [corners.pop()]

current_layer = []
seen_nodes = set()

def find_other_corner(corner):
    next_node = corner
    while True:
        for node in edge_list[next_node]:
            if len(edge_list[node]) == 2 and node not in two_adjacent_corners:
                return node
            if len(edge_list[node]) == 3 and node not in seen_nodes:
                next_node = node
                current_layer.append(node)
                seen_nodes.add(node)
                break

two_adjacent_corners.append(find_other_corner(two_adjacent_corners[0]))

layers = [current_layer]
while True:
    next_layer = []
    for node in layers[-1]:
        for new_node in edge_list[node]:
            if len(edge_list[new_node]) == 4 and new_node not in seen_nodes:
                next_layer.append(new_node)
                break

    if next_layer:
        layers.append(next_layer)
        seen_nodes.update(node for node in next_layer)
    else:
        break

middle_layer = layers[len(layers) // 2]
print(middle_layer[len(middle_layer) // 2])
