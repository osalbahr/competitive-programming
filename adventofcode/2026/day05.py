#!/usr/bin/env python3

import sys
from itertools import product as choose

buttons = [button.strip("[]") for button in input().split()]

all_presses  = [_ for _ in choose(buttons, repeat=1)]
all_presses += [_ for _ in choose(buttons, repeat=2)]
all_presses += [_ for _ in choose(buttons, repeat=3)]

def execute(presses):
    display = 0
    for button in presses:
        # button is a regular number

        try:
            number = int(button)
            if display == 0:
                display = number
            else:
                display = int(str(display) + str(number))

            continue
        except ValueError:
            ...

        # button is a command

        if button[0] == "*":
            display *= int(button[1:])
            continue

        if button[0] == "/":
            display //= int(button[1:])
            continue

        if button.count("->") == 1:
            pre, post = button.split("->")
            display = int(str(display).replace(pre, post))
            continue

        if button == "oct":
            display = int(oct(display)[2:])
            continue

        if button == "bksp":
            if len(str(display)) == 1:
                display = 0
            else:
                display = int(str(display)[:-1])
            continue

        print("Unknown button:", button)
        sys.exit(1)

    return display

displays = set()

for presses in all_presses:
    display = execute(presses)
    displays.add(display)

print(sum(displays))
