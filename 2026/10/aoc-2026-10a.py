#!/usr/bin/env python3

from collections import deque


def find_all(grid, value):
    return [
        (r, c)
        for r, row in enumerate(grid)
        for c, cell in enumerate(row)
        if cell == value
    ]


def find_path(grid, start, end):
    d = deque([(start, 0)])
    visited = {start}
    while d:
        (r, c), steps = d.popleft()
        if (r, c) == end:
            return steps
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < len(grid)
                and 0 <= nc < len(grid[0])
                and grid[nr][nc] != "#"
                and (nr, nc) not in visited
            ):
                visited.add((nr, nc))
                d.append(((nr, nc), steps + 1))
    raise ValueError("No path found")


def solve_part(part):
    grid = [list(line.strip()) for line in part.splitlines()]
    robots = find_all(grid, "@")
    shelters = find_all(grid, "S")
    steps = 0
    for robot, shelter in zip(robots, shelters):
        steps += find_path(grid, robot, shelter)
    return steps


with open(0) as f:
    parts = f.read().split("\n\n")

product = 1
for part in parts:
    product *= solve_part(part)
print(product)
