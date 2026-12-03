#!/usr/bin/env python3

from sys import stdin

grid = [line.strip() for line in stdin.readlines()]

squares = 0

for i in range(len(grid)):
    for j in range(len(grid[0])):
        io = i + 1
        jo = j + 1
        while io < len(grid) and jo < len(grid[0]):
            if grid[i][j] + grid[io][j] + grid[i][jo] + grid[io][jo] == "####":
                squares += 1

            io += 1
            jo += 1

print(squares)
