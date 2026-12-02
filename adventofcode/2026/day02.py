#!/usr/bin/env python3

pattern = "roygbv"
current_color = "r"
steps = 0

for color in input():
    diff = pattern.index(color) - pattern.index(current_color)
    if diff <= 0:
        diff += len(pattern)

    steps += diff
    current_color = color

print(steps)
