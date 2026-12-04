#!/usr/bin/env python3

# Cheating a little with some template code
import sys

input_file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(input_file, "r") as f:
    data = f.read().splitlines()

# Part 1
# Start: Thu Dec  3 23:05:16 EST 2026
# End: Thu Dec  3 23:10:16 EST 2026
# Wow. That went very smoothly. Biggest hangup was environment related (adding
# some samples and not having a run environment ready to go).

ans = 0
ROWS, COLS = len(data), len(data[0])
for row in range(ROWS - 1):
    for col in range(COLS - 1):
        for size in range(min(ROWS - row, COLS - col) - 1, 0, -1):
            ans += int(
                # Top Left
                data[row][col] ==
                # Bottom Left
                data[row + size][col] ==
                # Top Right
                data[row][col + size] ==
                # Bottom Right
                data[row + size][col + size] ==
                "#"
            )
print(ans)


# Part 2
# Start: Thu Dec  3 23:11:44 EST 2026
# End: Thu Dec  3 23:15:52 EST 2026
# Oops. Figured out the offset pretty quick but thought my test case was
# getting the wrong answer. Turns out I was just comparing the output of the
# wrong sample. Lost a little bit of time there. Fortunately, timestamp is
# accurate because I was confident I was right the first time.

ans2 = 0
for row in range(ROWS - 1):
    for col in range(COLS - 1):
        for size in range(min(ROWS - row, COLS - col) - 1, 0, -1):
            for offset in range(size):
                ans2 += int(
                    # Top Left
                    data[row][col + offset] ==
                    # Bottom Left
                    data[row + size - offset][col] ==
                    # Top Right
                    data[row + offset][col + size] ==
                    # Bottom Right
                    data[row + size][col + size - offset] ==
                    "#"
                )

print(ans2)
