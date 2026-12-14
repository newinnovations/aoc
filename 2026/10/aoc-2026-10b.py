#!/usr/bin/env python3

import heapq
from collections import deque


def find_all(grid, value):
    return [
        (r, c)
        for r, row in enumerate(grid)
        for c, cell in enumerate(row)
        if cell == value
    ]


# Create a map with distances from the shelter position to all (reachable) cells
def distance_map(grid, shelter):
    distances = {shelter: 0}
    d = deque([shelter])
    while d:
        r, c = d.popleft()
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            position = (nr, nc)
            if (
                0 <= nr < len(grid)
                and 0 <= nc < len(grid[0])
                and grid[nr][nc] != "#"
                and position not in distances
            ):
                distances[position] = distances[(r, c)] + 1
                d.append(position)
    return distances


# Heuristic function for A* search: returns the maximum distance of any robot to its shelter.
# Using the actual distances instead of manhattan distances (from the precomputed distance maps)
def heuristic(robots, distance_maps):
    return max(
        (
            distances.get(position, float("inf"))
            for position, distances in zip(robots, distance_maps)
        )
    )


# A* search function to find the shortest path for multiple robots moving
# simultaneously to their shelters
def astar_search(grid, robots, shelters):
    robots = tuple(robots)
    shelters = tuple(shelters)
    distance_maps = [distance_map(grid, shelter) for shelter in shelters]
    pq = [(heuristic(robots, distance_maps), 0, robots)]
    best_steps = {robots: 0}
    while pq:
        _, steps, current = heapq.heappop(pq)
        if steps != best_steps.get(current):
            continue
        if current == shelters:
            # print(f"Reached shelters with steps: {steps}")
            return steps
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            next_state = list(current)
            for i, (r, c) in enumerate(current):
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < len(grid)
                    and 0 <= nc < len(grid[0])
                    and grid[nr][nc] != "#"
                ):
                    next_state[i] = (nr, nc)
            next_state_tuple = tuple(next_state)
            next_steps = steps + 1
            if next_steps < best_steps.get(next_state_tuple, float("inf")):
                best_steps[next_state_tuple] = next_steps
                cost = next_steps + heuristic(next_state_tuple, distance_maps)
                heapq.heappush(pq, (cost, next_steps, next_state_tuple))
    raise ValueError("No path found")


def solve_part(part):
    grid = [list(line.strip()) for line in part.splitlines()]
    robots = find_all(grid, "@")
    shelters = find_all(grid, "S")
    return astar_search(grid, robots, shelters)


with open(0) as f:
    parts = f.read().split("\n\n")

product = 1
for part in parts:
    product *= solve_part(part)
print(product)
