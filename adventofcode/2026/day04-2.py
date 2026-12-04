#!/usr/bin/env python3

import sys

def validate(line, pattern):
    for i, ch in enumerate(line):
        if ch != "?" and ch != pattern[i % len(pattern)]:
            return False

    return True

barcode = "".join(line.strip() for line in sys.stdin)

for pattern_len in range(1, len(barcode) + 1):
    pattern = ["?"] * pattern_len
    for pattern_idx in range(len(pattern)):
        line_idx = pattern_idx
        while line_idx < len(barcode):
            if barcode[line_idx] != "?":
                pattern[pattern_idx] = barcode[line_idx]
                break

            line_idx += pattern_len

    if validate(barcode, pattern):
        print(pattern_len)
        break
