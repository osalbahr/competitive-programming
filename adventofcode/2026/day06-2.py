#!/usr/bin/env python3

import sys
from itertools import chain
from operator import add, sub

given_coordinates = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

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

seen_edge = []

def find_other_corner(corner):
    next_node = corner
    while True:
        for node in edge_list[next_node]:
            if len(edge_list[node]) == 2 and node not in two_adjacent_corners:
                return node
            if len(edge_list[node]) == 3 and node not in seen_edge:
                next_node = node
                seen_edge.append(node)
                break

second_corner = find_other_corner(two_adjacent_corners[0])
two_adjacent_corners.append(second_corner)

grid = [
      [two_adjacent_corners[0]]
    + seen_edge
    + [two_adjacent_corners[1]]
]

seen_grid = set(chain.from_iterable(grid))

def go_down(prev):
    for node in edge_list[prev]:
        if node not in seen_grid:
            seen_grid.add(node)
            return node

    return None

while True:
    next_layer = []
    for node in grid[-1]:
        found_down = go_down(node)
        if found_down:
            next_layer.append(found_down)
        else:
            break

    if not next_layer:
        break

    grid.append(next_layer)

def rotate90(v):
    return (-v[1], v[0])

for grid in [grid, grid[::-1]]:
    original_coordinates = {}

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            original_coordinates[grid[i][j]] = (i, j)

    shift = tuple(map(sub, given_coordinates["1"], original_coordinates["1"]))

    shifted_coordinates = {}

    for id, coordinates in original_coordinates.items():
        shifted_coordinates[id] = tuple(map(add, coordinates, shift))

    v2 = tuple(map(sub, shifted_coordinates["2"], shifted_coordinates["1"]))
    v3 = tuple(map(sub, shifted_coordinates["3"], shifted_coordinates["1"]))

    rotations = 0
    found = False
    for _ in range(4):
        if (
            tuple(map(add, shifted_coordinates["1"], v2)) == given_coordinates["2"]
            and tuple(map(add, shifted_coordinates["1"], v3)) == given_coordinates["3"]
        ):
            found = True
            break

        v2 = rotate90(v2)
        v3 = rotate90(v3)
        rotations += 1

    if found:
        # (x, y) -> id
        final_grid = {}
        for row in grid:
            for id in row:
                v = tuple(map(sub, shifted_coordinates[id], shifted_coordinates["1"]))
                for _ in range(rotations):
                    v = rotate90(v)
                final_grid[tuple(map(add, shifted_coordinates["1"], v))] = id

        for location, id in final_grid.items():
            if id == "2026":
                print(*location, sep=",")
