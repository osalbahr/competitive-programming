#!/usr/bin/env python3

import sys

counts = {}

for line in sys.stdin:
    id = int(line)
    if id in counts:
        counts[id] = counts[id] + 1
    else:
        counts[id] = 1

tuples = []
for key, val in counts.items():
    tuples.append((val, key))

tuples.sort(reverse=True)

total = 1
for i in range(3):
    total *= tuples[i][1]

print(total)
