import sys


def parse(program):
    instructions = []
    for line in program.splitlines():
        if not line.strip():
            continue

        instruction, *conditions = line.split(" if ")
        _, expression = instruction.split(" = ", 1)
        if expression.startswith("acc + "):
            operation = ("add", int(expression.removeprefix("acc + ")))
        else:
            operation = ("reflect", int(expression.removesuffix(" - acc")))

        condition = None
        if conditions:
            _, operator, threshold = conditions[0].split()
            condition = (operator, int(threshold))
        instructions.append((operation, condition))

    return instructions


def intersect(interval, lower=None, upper=None):
    start, end = interval
    if lower is not None:
        start = max(start, lower)
    if upper is not None:
        end = min(end, upper)
    return (start, end) if start <= end else None


def merge(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def count_preimages(program, target):
    intervals = [(target, target)]

    for (operation, argument), condition in reversed(program):
        if condition is None:
            active = (None, None)
            inactive = None
        elif condition[0] == "<":
            active = (None, condition[1] - 1)
            inactive = (condition[1], None)
        else:
            active = (condition[1] + 1, None)
            inactive = (None, condition[1])

        preimages = []
        for start, end in intervals:
            if operation == "add":
                mapped = (start - argument, end - argument)
            else:
                mapped = (argument - end, argument - start)

            part = intersect(mapped, *active)
            if part is not None:
                preimages.append(part)

            if inactive is not None:
                part = intersect((start, end), *inactive)
                if part is not None:
                    preimages.append(part)

        intervals = merge(preimages)

    return sum(end - start + 1 for start, end in intervals)


print(count_preimages(parse(sys.stdin.read()), 2026))
