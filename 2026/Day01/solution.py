#!/usr/bin/env python3

# Part 1
# Start: Tue Dec  1 21:06:59 EST 2026
# End: Tue Dec  1 21:10:20 EST 2026
#
# Converting my shell one-liner to Python

import sys
from collections import Counter
from math import prod

input_file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(input_file, "r") as f:
    data = list(map(int, f.read().splitlines()))

counter = Counter(data)
print(prod(map(lambda arg: arg[0], counter.most_common(3))))


# Part 2
# Start: Tue Dec  1 21:22:59 EST 2026
# End: Tue Dec  1 21:26:02 EST 2026
#
# Ironically I think my shell answer was more prepared... I kept mixing the
# indices up for the `most_common` call.
from operator import itemgetter

N = len(counter)

total = prod(counter.keys())
most_common = prod(map(itemgetter(0), counter.most_common(N - 3)))
print(total // most_common)

