#!/usr/bin/env python3
import sys

from math import prod
from typing import Callable, List

input_path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
with open(input_path, "r", encoding="utf-8") as file:
    data = file.read().strip()

# Add a "no-press" button by default
raw_buttons = data.split()
buttons: List[Callable[[int], int]] = [lambda x: x]
for button in raw_buttons:
    button = button[1:-1]
    if len(button) == 1:
        buttons.append(lambda x, b=int(button): x * 10 + b)
    elif button[0] == "*":
        buttons.append(lambda x, b=int(button[1:]): x * b)
    elif button[0] == "/":
        buttons.append(lambda x, b=int(button[1:]): x // b)
    elif button == "oct":
        buttons.append(lambda x: int(oct(x)[2:]))
    elif button == "bksp":
        buttons.append(lambda x: x // 10)
    else:
        a, b = button.split("->")
        buttons.append(lambda x, a=a, b=b: int(str(x).replace(a, b)))

# Part 1
# Start: Sat Dec  5 14:56:32 EST 2026
# Done Reading: Sat Dec  5 14:58:23 EST 2026
# End: Sat Dec  5 15:29:46 EST 2026
#
# I did not know that lambdas keep reference to the latest value of any outside
# variable, so I had to add default values to the lambdas to capture the
# current value of `button` in each iteration. Spent a decent bit of time on
# fixing this but I learned a about closures and variable scoping in Python lol


from typing import Set

def search(max_buttons: int = 3, max_num_size: int = 0) -> Set[int]:
    ans = []
    def build(taken: int = 0, running: int = 0) -> None:
        if max_buttons and taken == max_buttons:
            ans.append(running)
            return

        for i, op in enumerate(buttons):
            build(taken + 1, op(running))
    build()
    return set(ans)

print(sum(search()))

# Part 2
# Start: Sat Dec  5 15:32:10 EST 2026
# RecursionError: Sat Dec  5 15:40:34 EST 2026
# Sat Dec  5 15:52:08 EST 2026

# Just increase the recursion limit to avoid the RecursionError. This is a
# hack, but I don't feel like converting a queue.
sys.setrecursionlimit(10**6)

def search2(max_num_size: int = 0) -> Set[int]:
    ans = {0}
    def build(running: int = 0) -> None:
        for op in buttons:
            next_running = op(running)
            if next_running < 10 ** max_num_size and next_running not in ans:
                ans.add(next_running)
                build(op(running))
    build()
    return ans

print(sum(search2(max_num_size=4)))


# Reimplementing Part 2 with a queue
# Start: Sat Dec  5 15:53:51 EST 2026
# End: Sat Dec  5 15:55:55 EST 2026
from collections import deque

def search2_queue(max_num_size: int = 0) -> Set[int]:
    ans = {0}
    queue = deque([0])
    while queue:
        possible = queue.popleft()
        for button in buttons:
            next_possible = button(possible)
            if next_possible < 10 ** max_num_size and next_possible not in ans:
                ans.add(next_possible)
                queue.append(next_possible)
    return ans

print(sum(search2_queue(max_num_size=4)))

# Operation stack. Not timing since it is basically the same things.

def search2_stack(max_num_size: int = 0) -> Set[int]:
    ans = set()
    stack = [0]
    while stack:
        num = stack.pop()
        for button in buttons:
            if (next_num := button(num)) not in ans and next_num < 10 ** max_num_size:
                ans.add(next_num)
                stack.append(next_num)
    return ans

print(sum(search2_stack(max_num_size=4)))

