#!/usr/bin/env python3

LEFT, RIGHT, UP, DOWN = "l", "r", "u", "d"

TRACE_DIRS = {
    "F": {UP: RIGHT, LEFT: DOWN},
    "L": {DOWN: RIGHT, LEFT: UP},
    "7": {RIGHT: DOWN, UP: LEFT},
    "J": {DOWN: LEFT, RIGHT: UP},
    "-": {LEFT: LEFT, RIGHT: RIGHT},
    "|": {UP: UP, DOWN: DOWN},
}

TRACES = TRACE_DIRS.keys()

DIR = {
    LEFT: (0, -1),
    RIGHT: (0, 1),
    UP: (-1, 0),
    DOWN: (1, 0),
}

DIRS = set(DIR.keys())

TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

with open(0) as f:
    grid = [list(line.strip()) for line in f]
    nrows, ncols = len(grid), len(grid[0])


def get_neighbor(r, c, direction):
    dr, dc = DIR[direction]
    r1, c1 = r + dr, c + dc
    if 0 <= r1 < nrows and 0 <= c1 < ncols:
        return grid[r1][c1]
    return "#"


def trace_accepts_dir(trace, direction):
    if trace in ["#", "."]:
        return False
    else:
        return direction in TRACE_DIRS[trace]


def is_valid_trace(r, c, trace):
    required_dirs = TRACE_DIRS[trace].values()
    for dir in DIRS:
        neighbor = get_neighbor(r, c, dir)
        accepts_dir = trace_accepts_dir(neighbor, dir)
        if dir in required_dirs:
            if not accepts_dir and neighbor != ".":
                return False
        else:
            if accepts_dir:
                return False
    return True


while True:
    updated = False
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == ".":
                options = [option for option in TRACES if is_valid_trace(r, c, option)]
                if len(options) == 1:
                    grid[r][c] = options[0]
                    updated = True
    if not updated:
        break

time = 0
for r, row in enumerate(grid):
    for c, cell in enumerate(row):
        if cell in TIMES:
            time += TIMES[cell] * (1 + r + 1000 * c)
print(time)
