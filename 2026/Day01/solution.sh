#!/bin/sh

# Part 1
# Start: Tue Dec  1 20:56:53 EST 2026
# End: Tue Dec  1 21:05:45 EST 2026
#
# Started this in Python without any sort of templating when I realized "I
# think I can do this as a shell one-liner". This is that. Took a minute to get
# all the numbers in one line for bc. I was going to use sed to remove the
# prefix from the `uniq -c` output, but realized that I didn't have a great
# delimiter so I could just use `grep -oE` to pattern match the digits. Once I
# had just the digits and not their frequencies, I tried `tr '\n' '+'` but that
# left a trailing `+`. I tried to remove it with `cut -b -1`, but that just
# gave me the first byte. I tried `command paste` but couldn't learn it fast
# enough.

sort -n < "${1:-input.txt}" | uniq -c | sort -n | tail -n 3 | grep -oE '\d+$' | xargs echo | tr ' ' '*' | bc


# Rewriting this I'd do something like
sort -n < "${1:-input.txt}" | uniq -c | sort -nr | sed -e 's/.* //' -e '3q' | command paste -sd'*' | bc

# Part 2
#
# I'm curious... going to see if this would've been faster. Obviously don't
# need to reread the problem statement, so some time will be saved there,
# but still curious.
#
# Start: Tue Dec  1 21:28:16 EST 2026
# End: Tue Dec  1 21:28:28 EST 2026
#
# Lol yeah, just remove the reverse on the sort. Based on my original
# implementation, I would've swapped out `tail` for `head` and gotten the same
# answer.
sort -n < "${1:-input.txt}" | uniq -c | sort -n | sed -e 's/.* //' -e '3q' | command paste -sd'*' | bc
