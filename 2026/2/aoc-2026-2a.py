#!/usr/bin/env python3

colors = "roygbv"
current = "r"

# Read input from stdin and split into a list of characters
with open(0) as f:
    input = list(f.read().strip())

distance = 0
for c in input:
    p1 = colors.index(current)
    p2 = colors.index(c)
    if p1 >= p2:
        p2 += len(colors)
    distance += p2 - p1
    current = c

print(distance)
