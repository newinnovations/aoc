#!/usr/bin/env python3

import math

with open(0) as f:
    seed = f.readline().split()[1]
    start = int(f.readline().split()[2])
    length = int(f.readline().split()[2])

start += 100000000000000


# Recursive seed lookup
#
# The position where a new extension to the seed starts
# is given by the step:
#
#   pos = {initial seed length} + step * (step - 1) / 2
#
#   (step is 1-based, pos is 0-based)
#
def seed_at(pos):
    if pos < len(seed):
        return seed[pos]
    # This is the reverse function to find the step
    step = int((1 + math.sqrt(1 + 8 * (pos - len(seed)))) / 2)
    step_start = step * (step - 1) // 2 + len(seed)
    offset = pos - step_start
    char_at = 2 * step - 2 - offset
    return seed_at(char_at)


for pos in range(start, start + length):
    print(seed_at(pos - 1), end="")
print()
