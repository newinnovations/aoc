#!/usr/bin/env python3
import sys


def count_squares(grid):
    points = [
        (row, column)
        for row, line in enumerate(grid)
        for column, cell in enumerate(line)
        if cell == "#"
    ]
    trees = set(points)

    # Each square has four sides, so side-based enumeration counts it four times.
    side_count = 0
    for first_index, (row_a, column_a) in enumerate(points):
        for second_index in range(first_index + 1, len(points)):
            row_b, column_b = points[second_index]
            row_delta = row_b - row_a
            column_delta = column_b - column_a
            for row_offset, column_offset in (
                (-column_delta, row_delta),
                (column_delta, -row_delta),
            ):
                if (row_a + row_offset, column_a + column_offset) in trees and (
                    row_b + row_offset,
                    column_b + column_offset,
                ) in trees:
                    side_count += 1
    return side_count // 4


def main():
    grid = [line.strip() for line in sys.stdin if line.strip()]
    print(count_squares(grid))


if __name__ == "__main__":
    main()
