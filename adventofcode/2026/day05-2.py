#!/usr/bin/env python3

import sys
from itertools import product as choose
from collections import deque

buttons = [button.strip("[]") for button in input().split()]

all_presses  = [_ for _ in choose(buttons, repeat=1)]
all_presses += [_ for _ in choose(buttons, repeat=2)]
all_presses += [_ for _ in choose(buttons, repeat=3)]

def press(display, button):
    # button is a regular number

    try:
        number = int(button)
        if display == 0:
            display = number
        else:
            display = int(str(display) + str(number))

        return display if len(str(display)) <= 4 else 0
    except ValueError:
        ...

    # button is a command

    if button[0] == "*":
        display *= int(button[1:])
        return display if len(str(display)) <= 4 else 0

    if button[0] == "/":
        display //= int(button[1:])
        return display if len(str(display)) <= 4 else 0

    if button.count("->") == 1:
        pre, post = button.split("->")
        display = int(str(display).replace(pre, post))
        return display if len(str(display)) <= 4 else 0

    if button == "oct":
        display = int(oct(display)[2:])
        return display if len(str(display)) <= 4 else 0

    if button == "bksp":
        if len(str(display)) == 1:
            display = 0
        else:
            display = int(str(display)[:-1])

        return display if len(str(display)) <= 4 else 0

    print("Unknown button:", button)
    sys.exit(1)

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
