#!/usr/bin/env python3

from sympy import Symbol, linsolve

symbol_dict = {}


def get_var(name):
    if name not in symbol_dict:
        symbol_dict[name] = Symbol(name)
    return symbol_dict[name]


# Read input and build linear equations for x and y coordinates of nodes
# (each equation is such that its left-hand side equals zero)
eq_x = list()
eq_y = list()
with open(0) as f:
    for line in f:
        parts = line.strip().split()
        if "at" in parts:
            node = parts[0]
            coords = tuple(map(int, parts[3].split(",")))
            eq_x.append(get_var(node) - coords[0])
            eq_y.append(get_var(node) - coords[1])
        elif "from" in parts:
            node, base = parts[0], parts[4]
            offset = tuple(map(int, parts[2].split(",")))
            eq_x.append(get_var(node) - get_var(base) - offset[0])
            eq_y.append(get_var(node) - get_var(base) - offset[1])
        elif "between" in parts:
            start, middle, end = parts[3], parts[0], parts[5]
            eq_x.append(2 * get_var(middle) - get_var(start) - get_var(end))
            eq_y.append(2 * get_var(middle) - get_var(start) - get_var(end))
        else:
            raise ValueError(f"Unrecognized line format: {line}")

# And then just let sympy solve the linear equations for the coordinates of X
symbols = list(symbol_dict.values())
X = get_var("X")

solution_x = linsolve(eq_x, symbols)
solution_y = linsolve(eq_y, symbols)

coord_x = list(solution_x)[0][symbols.index(X)]  # type: ignore
coord_y = list(solution_y)[0][symbols.index(X)]  # type: ignore

# More a math problem than a programming one
print(f"{coord_x},{coord_y}")
