#!/usr/bin/env python3

with open(0) as f:
    grid = [list(line.strip()) for line in f]
    nrows, ncols = len(grid), len(grid[0])

squares = set()
for r1 in range(nrows):
    for c1 in range(ncols):
        if grid[r1][c1] != "#":
            continue
        # Find another corner
        for r2 in range(nrows):
            for c2 in range(ncols):
                if (r1 == r2 and c1 == c2) or grid[r2][c2] != "#":
                    continue
                # Now, check if these two corners form a valid square, accounting for rotation
                r3 = r1 + (c2 - c1)
                c3 = c1 - (r2 - r1)
                # Check if the third corner is within bounds and is a "#", otherwise skip
                if not (0 <= r3 < nrows and 0 <= c3 < ncols and grid[r3][c3] == "#"):
                    continue
                r4 = r3 + (r2 - r1)
                c4 = c3 + (c2 - c1)
                # Same with fourth corner: check if it's within bounds and is a "#", otherwise skip
                if 0 <= r4 < nrows and 0 <= c4 < ncols and grid[r4][c4] == "#":
                    squares.add(tuple(sorted([(r1, c1), (r2, c2), (r3, c3), (r4, c4)])))

print(len(squares))
