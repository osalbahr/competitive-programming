#!/usr/bin/env python3

import sys

total = 0

def validate(line, pattern):
    for i, ch in enumerate(line):
        if ch != "?" and ch != pattern[i % len(pattern)]:
            return False

    return True

for line in sys.stdin:
    line = line.strip()
    for pattern_len in range(1, len(line) + 1):
        pattern = ["?"] * pattern_len
        for pattern_idx in range(len(pattern)):
            line_idx = pattern_idx
            while line_idx < len(line):
                if line[line_idx] != "?":
                    pattern[pattern_idx] = line[line_idx]
                    break

                line_idx += pattern_len

        if validate(line, pattern):
            total += pattern_len
            break

print(total)
