#!/usr/bin/env python3

from collections import Counter

pattern = "roygbv"
current_color = "r"
steps = 0

counts = Counter(input())

while counts.most_common(1)[0][1] > 0:
    max_diff = -1
    next_color = counts.most_common(1)[0][0]
    for color in pattern:
        if counts[color] <= 0:
            continue

        diff = pattern.index(color) - pattern.index(current_color)
        if diff <= 0:
            diff += len(pattern)

        if diff > max_diff:
            next_color = color
            max_diff = diff

    steps += max_diff
    counts[next_color] -= 1
    current_color = next_color

print(steps)
