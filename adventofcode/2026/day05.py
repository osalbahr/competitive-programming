#!/usr/bin/env python3

import sys
from itertools import product as choose

buttons = [button.strip("[]") for button in input().split()]

all_presses  = [_ for _ in choose(buttons, repeat=1)]
all_presses += [_ for _ in choose(buttons, repeat=2)]
all_presses += [_ for _ in choose(buttons, repeat=3)]

def execute(presses: list[str]):
    display = 0
    for button in presses:
        # button is a regular number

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

    return display

displays = set()

for presses in all_presses:
    display = execute(presses)
    displays.add(display)

print(sum(displays))
