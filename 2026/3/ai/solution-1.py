#!/usr/bin/env python3
import sys


def count_squares(grid):
    tree_columns = [
        [column for column, cell in enumerate(row) if cell == "#"] for row in grid
    ]
    row_masks = [sum(1 << column for column in columns) for columns in tree_columns]

    total = 0
    height = len(grid)
    for top_row, columns in enumerate(tree_columns):
        for left_index, left in enumerate(columns):
            for right_index in range(left_index + 1, len(columns)):
                right = columns[right_index]
                bottom_row = top_row + right - left
                if bottom_row >= height:
                    continue
                corners = (1 << left) | (1 << right)
                if row_masks[bottom_row] & corners == corners:
                    total += 1
    return total


def main():
    grid = [line.strip() for line in sys.stdin if line.strip()]
    print(count_squares(grid))


if __name__ == "__main__":
    main()
