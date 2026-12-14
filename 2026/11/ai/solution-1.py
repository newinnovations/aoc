import sys


def run(program, acc):
    for line in program.splitlines():
        if not line.strip():
            continue

        instruction, *conditions = line.split(" if ")
        _, expression = instruction.split(" = ", 1)

        if conditions:
            _, operator, threshold = conditions[0].split()
            threshold = int(threshold)
            if operator == "<" and not acc < threshold:
                continue
            if operator == ">" and not acc > threshold:
                continue

        if expression.startswith("acc + "):
            acc += int(expression.removeprefix("acc + "))
        else:
            value = int(expression.removesuffix(" - acc"))
            acc = value - acc

    return acc


print(run(sys.stdin.read(), 2026))
