#!/usr/bin/env python3

from sys import stdin
from operator import sub, add

grid = [line.strip() for line in stdin.readlines()]

squares = 0

def rotate90(v):
    return (v[1], -v[0])

def neg(p):
    return p[0] < 0 or p[1] < 0

for i1 in range(len(grid)):
    for j1 in range(len(grid[0])):
        if grid[i1][j1] != "#":
            continue
        for i2 in range(i1, len(grid)):
            for j2 in range(j1 + 1, len(grid[0])):
                if i1 == i2 and j1 == j2:
                    continue

                p1 = (i1, j1)
                p2 = (i2, j2)
                v1 = tuple(map(sub, p2, p1))

                v2 = rotate90(v1)
                p3 = tuple(map(add, p2, v2))

                v3 = rotate90(v2)
                p4 = tuple(map(add, p3, v3))

                if neg(p1) or neg(p2) or neg(p3) or neg(p4):
                    continue

                try:
                    if (
                        grid[p1[0]][p1[1]]
                        + grid[p2[0]][p2[1]]
                        + grid[p3[0]][p3[1]]
                        + grid[p4[0]][p4[1]]
                        == "####"
                    ):
                        squares += 1
                except IndexError:
                    ...

print(squares)
