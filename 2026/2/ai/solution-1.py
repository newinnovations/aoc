#!/usr/bin/env python3

COLORS = "roygbv"


def travel_distance(program: str) -> int:
    position = 0  # The robot starts at red.
    distance = 0

    for color in program:
        target = COLORS.index(color)
        steps = (target - position) % len(COLORS)
        distance += steps or len(COLORS)
        position = target

    return distance


assert travel_distance("obbvb") == 16
assert travel_distance("roygbv") == 11
assert travel_distance("vbgyor") == 30
assert travel_distance("vvvvvv") == 35

with open(0) as source:
    program = source.read().strip()

print(travel_distance(program))
