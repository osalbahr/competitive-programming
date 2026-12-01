#!/usr/bin/env python3

from sys import stdin
from collections import Counter
from math import prod

print(prod(map(int, (id[0] for id in Counter(stdin).most_common()[:-3-1:-1]))))
