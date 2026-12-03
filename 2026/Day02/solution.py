#!/usr/bin/env python3

# Cheating a little with some template code
import sys

input_file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(input_file, "r") as f:
    program = f.read().strip()

# Part 1
# Start: Wed Dec  2 20:17:14 EST 2026
# Finally Understand It: Wed Dec  2 20:20:35 EST 2026
# End: Wed Dec  2 20:32:25 EST 2026
#
#
# Turns out I didn't understand it still... Not sure why I struggled to read
# this problem so bad. Super easy problem, but I was not getting it. Didn't
# copy the sample input right (copied the roygbv instead of the program),
# and failed to save it so I had to figure out the weirdness there too. Oh
# well. Solved it eventually.

colors = "roygbv"

ans = 0
ans2 = 0
idx = 0
for next_color in program:
    # Could replace this with some distance math, but I don't want to figure
    # that out right now.
    #
    # Returned for this ^
    # Start: Wed Dec  2 21:11:40 EST 2026
    # End: Wed Dec  2 21:12:43 EST 2026
    # That was easier than I thought it'd be.
    ans2 += (colors.index(next_color) - idx) % len(colors)
    while colors[idx] != next_color:
        ans += 1
        idx = (idx + 1) % len(colors)

    idx = (idx + 1) % len(colors)
    ans += 1
    ans2 += 1
print(ans - 1)
print(ans2 - 1)

# Part 2
# Start: Wed Dec  2 20:34:35 EST 2026
# End: Wed Dec  2 20:52:16 EST 2026
#
# Couldn't decide if I wanted to use a counter or sorting for this. Played a
# little with both approaches. Definitely took longer than I wanted for this
# but I cannot focus right now so I'm not going to read too much into it.

from collections import Counter

ans = 0
idx = 0
remaining = Counter(program)
for _ in range(len(program)):
    dist = len(colors)
    while remaining[colors[idx]] == 0:
        idx = (idx - 1) % len(colors)
        dist -= 1
    remaining[colors[idx]] -= 1
    ans += dist

print(ans)


# Going to see if I can optimize this
# Start: Wed Dec  2 20:54:21 EST 2026
# End: Wed Dec  2 21:10:06 EST 2026
#
# I think this is as good as I care to get it.
ans = 0
counter = Counter(program)
furthest = "rvbgyo"

last = "r"
for color in furthest:
    if (c := counter[color]):
        # Dist since the last one we had
        ans += len(colors) - (furthest.index(color) - furthest.index(last))

        # Dist between any two
        ans += len(colors) * (c - 1)

        last = color

print(ans)
