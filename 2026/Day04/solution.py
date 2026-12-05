#!/usr/bin/env python3

# Cheating a little with some template code
import sys

input_file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(input_file, "r") as f:
    data = f.read().splitlines()

# Part 1
# Start: Sat Dec  5 00:31:47 EST 2026
# Done Reading: Sat Dec  5 00:34:39 EST 2026
# End: Sat Dec  5 00:50:23 EST 2026
# I wanted to start with binary search for the string length, but I realized
# that we can't do that because while a `True` state does imply a potentially
# smaller split, a `False` state tells us nothing.
#
# For example, take "rgr???", We know that at length 3 we can split, but can we
# go smaller? Yes, we can go to length 2. However, with "rgr??r", we cannot go
# to length 2.
#
# Now take something like "roror?". At length 3, we cannot split, but does that
# mean we should try something smaller or bigger? Well, both work. We can go to
# length 4 or length 2.
#
# We could make some suffix-based optimizations I think. Maybe I'll come back
# for those. For example, with "roror?", we can see that our matching length
# is [2, 1, 2, 1, 2, 1]. Every two steps is a 2, that means we can use a split
# length of 2. It gets a little weird with the whole "cut off the last one"
# issue, but I think there might be something there.

def can_split(code: str, size: int) -> bool:
    C = len(code)
    target = list(code[:size])
    for i in range(size, C, size):
        for j in range(size):
            idx = i + j
            if idx >= C:
                break

            found = code[idx]
            if target[j] == "?" and found != "?":
                target[j] = found
            elif found not in ("?", target[j]):
                return False

    return True

ans = 0
for code in data:
    smallest_split = len(code)
    for i in range(1, len(code)):
        if can_split(code, i):
            smallest_split = min(smallest_split, i)
            break
    ans += smallest_split
print(ans)

# Part 2
# Start: Sat Dec  5 01:01:14 EST 2026
# Done Reading: Sat Dec  5 01:01:33 EST 2026
# End: Sat Dec  5 01:02:21 EST 2026
# Glad I wrote it as a function lol.
joined = "".join(data)
for i in range(1, len(joined)):
    if can_split(joined, i):
        print(i)
        break

