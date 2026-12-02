#!/usr/bin/env python3

from collections import Counter

COLORS = "roygbv"


def travel_distance(program: str) -> int:
    remaining = Counter(program)
    position = 0  # The robot starts at red.
    distance = 0

    for _ in range(len(program)): 
        for steps in range(len(COLORS), 0, -1):
            target = (position + steps) % len(COLORS)
            color = COLORS[target]
            if remaining[color]:
                remaining[color] -= 1
                distance += steps
                position = target
                break

    return distance


assert travel_distance("rybryb") == 32
assert travel_distance("vrvbvg") == 33
assert travel_distance("groovyyoyo") == 55
assert travel_distance("roygbvroygbvroygbv") == 103

with open(0) as source:
    program = source.read().strip()

print(travel_distance(program))
