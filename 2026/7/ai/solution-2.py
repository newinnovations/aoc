import re
import sys
from fractions import Fraction


AT = re.compile(r"([A-Z]+) is at (-?\d+),(-?\d+)$")
OFFSET = re.compile(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$")
BETWEEN = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$")


def parse(lines):
    rules = []
    for line_number, raw_line in enumerate(lines, 1):
        line = raw_line.strip()
        if not line:
            continue
        if match := AT.fullmatch(line):
            name, x, y = match.groups()
            rules.append(("at", name, (Fraction(x), Fraction(y)), line_number))
        elif match := OFFSET.fullmatch(line):
            name, dx, dy, base = match.groups()
            rules.append(("offset", name, (int(dx), int(dy)), base, line_number))
        elif match := BETWEEN.fullmatch(line):
            name, first, second = match.groups()
            rules.append(("between", name, first, second, line_number))
        else:
            raise ValueError(f"unrecognized instruction on line {line_number}: {line}")
    return rules


def solve(rules, target):
    names = set()
    equations = []

    def add_terms(terms):
        coefficients = {}
        for name, coefficient in terms:
            coefficients[name] = coefficients.get(name, 0) + coefficient
        return {name: coefficient for name, coefficient in coefficients.items() if coefficient}

    for rule in rules:
        kind = rule[0]
        if kind == "at":
            _, name, point, line_number = rule
            names.add(name)
            equations.append(([(name, 1)], point, line_number))
        elif kind == "offset":
            _, name, offset, base, line_number = rule
            names.update((name, base))
            equations.append(([(name, 1), (base, -1)], offset, line_number))
        else:
            _, name, first, second, line_number = rule
            names.update((name, first, second))
            equations.append(([(name, 2), (first, -1), (second, -1)], (0, 0), line_number))

    indices = {name: index for index, name in enumerate(sorted(names))}
    basis = {}
    for terms, point, line_number in equations:
        row = {indices[name]: Fraction(coefficient) for name, coefficient in add_terms(terms).items()}
        values = [Fraction(point[0]), Fraction(point[1])]
        while row:
            pivot = min(row)
            factor = row[pivot]
            if pivot not in basis:
                basis[pivot] = (
                    {column: coefficient / factor for column, coefficient in row.items()},
                    tuple(value / factor for value in values),
                )
                break

            basis_row, basis_values = basis[pivot]
            for column, coefficient in basis_row.items():
                updated = row.get(column, Fraction(0)) - factor * coefficient
                if updated:
                    row[column] = updated
                else:
                    row.pop(column, None)
            values = [value - factor * basis_values[i] for i, value in enumerate(values)]
        else:
            if any(values):
                raise ValueError(f"inconsistent instructions on line {line_number}")

    if target not in indices:
        raise ValueError(f"could not determine coordinates for {target}")

    free_columns = set(range(len(indices))) - basis.keys()
    expressions = {
        column: ({column: Fraction(1)}, (Fraction(0), Fraction(0)))
        for column in free_columns
    }
    for pivot in sorted(basis, reverse=True):
        row, values = basis[pivot]
        free_coefficients = {}
        point = list(values)
        for column, factor in row.items():
            if column == pivot:
                continue
            expression, dependency_point = expressions[column]
            for free_column, coefficient in expression.items():
                updated = free_coefficients.get(free_column, Fraction(0)) - factor * coefficient
                if updated:
                    free_coefficients[free_column] = updated
                else:
                    free_coefficients.pop(free_column, None)
            point = [point[i] - factor * dependency_point[i] for i in range(2)]
        expressions[pivot] = (free_coefficients, tuple(point))

    free_coefficients, point = expressions[indices[target]]
    if free_coefficients:
        raise ValueError(f"could not determine coordinates for {target}")
    return point


def format_coordinate(value):
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "X"
    print(*(format_coordinate(value) for value in solve(parse(sys.stdin), target)), sep=",")
