#!/usr/bin/env python3

import sys
from itertools import product as choose
from collections import deque

buttons = [button.strip("[]") for button in input().split()]

all_presses  = [_ for _ in choose(buttons, repeat=1)]
all_presses += [_ for _ in choose(buttons, repeat=2)]
all_presses += [_ for _ in choose(buttons, repeat=3)]

def press(display, button):
    match button:
        case button if button.isdigit():
            number = int(button)
            if display == 0:
                display = number
            else:
                display = int(str(display) + str(number))
        case button if button.startswith("*"):
            display *= int(button[1:])
        case button if button.startswith("/"):
            display //= int(button[1:])
        case button if button.count("->") == 1:
            pre, post = button.split("->")
            display = int(str(display).replace(pre, post))
        case button if button == "oct":
            display = int(f"{display:o}")
        case button if button == "bksp":
            if len(str(display)) == 1:
                display = 0
            else:
                display = int(str(display)[:-1])

    return display if len(str(display)) <= 4 else 0

displays = set([0])
queue = deque(displays)

while queue:
    display = queue.pop()
    for button in buttons:
        new_display = press(display, button)
        if new_display not in displays:
            queue.append(new_display)
            displays.add(new_display)

print(sum(displays))
