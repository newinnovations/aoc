#!/usr/bin/env python3

with open(0) as f:
    grid = [list(line.strip()) for line in f]
    nrows, ncols = len(grid), len(grid[0])

total = 0
for r_start in range(nrows - 1):
    for c_start in range(ncols - 1):
        if grid[r_start][c_start] != "#":
            continue
        # Max width for the square starting at (r_start, c_start)
        max_w = min(nrows - r_start, ncols - c_start)
        for width in range(1, max_w):
            r_end = r_start + width
            c_end = c_start + width
            if c_end >= ncols or r_end >= nrows:
                continue
            if (
                grid[r_end][c_start] == "#"
                and grid[r_start][c_end] == "#"
                and grid[r_end][c_end] == "#"
            ):
                total += 1
print(total)
