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


def get_options(r, c):
    return [option for option in TRACES if is_valid_trace(r, c, option)]


# Step 1: solve the grid as much as possible using constraint propagation (part 1)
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


# Visual inspection of the grid after solving part 1 shows that about 90% of the grid is
# filled with valid traces. And the remaining empty cells that need to be filled are grouped
# in small clusters. Idea is to identify these clusters and attempt to solve them individually.

unsolved = {
    (r, c) for r, row in enumerate(grid) for c, cell in enumerate(row) if cell == "."
}

# print("Number of unsolved cells:", len(unsolved))  # 1986


# Step 2: group unsolved cells into clusters based on proximity
def group_dist(group, cell):
    return min(abs(g[0] - cell[0]) + abs(g[1] - cell[1]) for g in group)


# Take a cell from the unsolved set and try to group it with nearby cells
groups = []
while unsolved:
    group = {unsolved.pop()}
    while True:
        added = False
        for cell in unsolved:
            if group_dist(group, cell) == 1:
                group.add(cell)
                added = True
        unsolved -= group
        if not added:
            break
    groups.append(group)

# print("Number of groups:", len(groups))  # 223


# Helper function to try placing a trace in a cell and propagate constraints within the group
def try_cell(group, r, c, option):
    grid[r][c] = option
    placed = {(r, c)}
    while True:
        updated = False
        for r, c in group:
            cell = grid[r][c]
            if cell == ".":
                options = [option for option in TRACES if is_valid_trace(r, c, option)]
                if len(options) == 1:
                    grid[r][c] = options[0]
                    placed.add((r, c))
                    updated = True
        if not updated:
            break
    return placed


# A loop that takes `max_steps` means the grid contains a full snake, so it is not an internal loop
max_steps = sum(cell != "#" for row in grid for cell in row)


# Check if a trace at (r, c) forms an internal loop
def check_internal_loop(grid, r, c):
    loop_r, loop_c = r, c
    dir = list(TRACE_DIRS[grid[r][c]].values())[0]
    steps = 0
    while True:
        dr, dc = DIR[dir]
        loop_r += dr
        loop_c += dc
        steps += 1
        if loop_r == r and loop_c == c:
            return steps != max_steps
        if grid[loop_r][loop_c] == ".":
            return False
        dir = TRACE_DIRS[grid[loop_r][loop_c]][dir]


# Check each placed cell for an internal loop
def has_internal_loop(grid, placed):
    for r, c in placed:
        if check_internal_loop(grid, r, c):
            return True
    return False


# Find a unique solution for the given group of unsolved cells
# If there are multiple solutions, we detect that and return None
#
# It is only a valid solution if there are no internal loops.
# We need to check if any of the placed cells introduces an
# internal loop. In the previous version we did it after placing all
# cells, but now we check incrementally during backtracking.
def find_unique_solution(grid, unsolved):
    solutions = []

    def backtrack(remaining):
        # Abort early if we already proved the solution isn't unique
        if len(solutions) > 1:
            return

        # Base case: all cells placed
        if not remaining:
            # Save a snapshot of the grid before backtracking erases it
            solutions.append([row[:] for row in grid])
            return

        # 1. MRV Heuristic: choose the cell with the fewest options first.
        options = [(get_options(r, c), (r, c)) for r, c in remaining]
        min_options, (r, c) = min(options, key=lambda x: len(x[0]))

        # 2. Try each option for the chosen cell and recurse
        for option in min_options:
            placed = try_cell(remaining, r, c, option)

            # `placed` is never empty, so no need to check if it's empty

            if not has_internal_loop(grid, placed):
                # Only explore further if no internal loop was detected
                backtrack(remaining - placed)

            # 3. Always backtrack to explore other branches (or clean up)
            for r2, c2 in placed:
                grid[r2][c2] = "."

            # Stop checking remaining options if we already found multiple solutions
            if len(solutions) > 1:
                return

    backtrack(unsolved)

    # Return the single valid grid, or None if 0 or 2+ solutions exist
    if len(solutions) == 1:
        return solutions[0]
    return None


# Keep trying to solve groups until no groups remain
while groups:
    todo = []
    for group in groups:
        solution = find_unique_solution(grid, group)
        if solution is None:
            todo.append(group)
        else:
            grid = solution
    groups = todo

# Calculate the total time based on the traces in the grid
time = 0
for r, row in enumerate(grid):
    for c, cell in enumerate(row):
        if cell in TIMES:
            time += TIMES[cell] * (1 + r + 1000 * c)
print(time)
