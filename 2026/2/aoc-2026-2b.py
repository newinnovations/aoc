#!/usr/bin/env python3

colors = "roygbv"
current = "r"

# Read input from stdin and split into a list of characters
with open(0) as f:
    input = list(f.read().strip())

distance = 0
while input:
    for max_dist in range(len(colors), 0, -1):
        col = colors[(colors.index(current) + max_dist) % len(colors)]
        if col in input:
            input.remove(col)
            current = col
            distance += max_dist
            break

print(distance)
