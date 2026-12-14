#!/usr/bin/env python3

with open(0) as f:
    rules = [line.strip() for line in f]


acc = 2026
for rule in rules:
    parts = rule.split()
    if len(parts) == 9:
        assert parts[6] == "acc"
        if parts[7] == "<":
            if not acc < int(parts[8]):
                continue
        elif parts[7] == ">":
            if not acc > int(parts[8]):
                continue
        else:
            raise ValueError(f"Unexpected operator: {parts[7]}")

    if parts[3] == "+":
        if parts[2] == "acc":
            acc += int(parts[4])
        else:  # parts[4] == "acc":
            acc += int(parts[2])
    elif parts[3] == "-":
        if parts[2] == "acc":
            acc -= int(parts[4])
        else:  # parts[4] == "acc":
            acc = int(parts[2]) - acc

print(acc)
