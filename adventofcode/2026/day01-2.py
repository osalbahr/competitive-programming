#!/usr/bin/env python3

from sys import stdin
from collections import Counter
from math import prod

id_counter = Counter(map(int, list(stdin)))
print(prod(id for id, _ in id_counter.most_common()[:-3-1:-1]))
