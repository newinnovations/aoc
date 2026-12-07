import re
import sys
from fractions import Fraction


AT = re.compile(r"([A-Z]+) is at (-?\d+),(-?\d+)")
OFFSET = re.compile(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)")
BETWEEN = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


def solve(text):
    rules = []
    locations = {}

    def set_location(name, x, y):
        point = (Fraction(x), Fraction(y))
        if name in locations and locations[name] != point:
            raise ValueError(f"Conflicting coordinates for {name}: {locations[name]} and {point}")
        if name not in locations:
            locations[name] = point
            return True
        return False

    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if match := AT.fullmatch(line):
            name, x, y = match.groups()
            set_location(name, int(x), int(y))
            rules.append(("at", name))
        elif match := OFFSET.fullmatch(line):
            name, dx, dy, reference = match.groups()
            rules.append(("offset", name, int(dx), int(dy), reference))
        elif match := BETWEEN.fullmatch(line):
            name, first, second = match.groups()
            rules.append(("between", name, first, second))
        else:
            raise ValueError(f"Invalid instruction: {line}")

    changed = True
    while changed:
        changed = False
        for rule in rules:
            if rule[0] == "at":
                continue
            if rule[0] == "offset":
                _, name, dx, dy, reference = rule
                if reference in locations:
                    x, y = locations[reference]
                    changed |= set_location(name, x + dx, y + dy)
                if name in locations:
                    x, y = locations[name]
                    changed |= set_location(reference, x - dx, y - dy)
            else:
                _, name, first, second = rule
                if first in locations and second in locations:
                    x1, y1 = locations[first]
                    x2, y2 = locations[second]
                    changed |= set_location(name, (x1 + x2) / 2, (y1 + y2) / 2)
                if name in locations and first in locations:
                    x, y = locations[name]
                    x1, y1 = locations[first]
                    changed |= set_location(second, 2 * x - x1, 2 * y - y1)
                if name in locations and second in locations:
                    x, y = locations[name]
                    x2, y2 = locations[second]
                    changed |= set_location(first, 2 * x - x2, 2 * y - y2)

    if "SHOVEL" not in locations:
        raise ValueError("Could not determine SHOVEL coordinates")

    def format_coordinate(value):
        if value.denominator != 1:
            raise ValueError(f"SHOVEL coordinate is not an integer: {value}")
        return str(value.numerator)

    x, y = locations["SHOVEL"]
    return f"{format_coordinate(x)},{format_coordinate(y)}"


if __name__ == "__main__":
    print(solve(sys.stdin.read()))
