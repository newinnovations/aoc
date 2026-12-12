#!/usr/bin/env python3

import heapq
from collections import deque
from functools import cache

ROOMS = {}
with open(0) as f:
    room_data = f.read().strip().split("\n\n\n")
    for room_name in room_data:
        parts = room_name.split("\n\n")
        name = parts[0][6]
        recursive = parts[1].split("\n")
        mundane = parts[2].split("\n")
        ROOMS[name] = {"recursive": recursive, "mundane": mundane}
size = len(ROOMS["T"]["recursive"])

LEFT, RIGHT, TOP, BOTTOM = "L", "R", "T", "B"
mid = size // 2
DOOR_COORD = {
    LEFT: (mid, 0),
    RIGHT: (mid, size - 1),
    TOP: (0, mid),
    BOTTOM: (size - 1, mid),
}
DIR = {LEFT: (0, -1), RIGHT: (0, 1), TOP: (-1, 0), BOTTOM: (1, 0)}
DIRS = DIR.keys()

OPPOSITE = {LEFT: RIGHT, RIGHT: LEFT, TOP: BOTTOM, BOTTOM: TOP}


# Use BFS to find shortest paths between doors in a room for mundane layouts
#
# We are counting the start cell as 1 to count the number of steps
# including the start cell
def shortest_path_length(room, start, finish):
    d = deque([(start, 1)])
    visited = {start}
    while d:
        (x, y), dist = d.popleft()
        if (x, y) == finish:
            return dist
        for dx, dy in DIR.values():
            nx, ny = x + dx, y + dy
            if 0 <= nx < size and 0 <= ny < size and room[nx][ny] != "#":
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    d.append(((nx, ny), dist + 1))
    return None  # No path found


# Generic Dijkstra's algorithm for finding shortest paths in a grid with directional constraints
# and associated costs taken from 2024:16b
#
# state: row, column, direction
type state_type = tuple[int, int, str]

# Note: we assume here that with the recursive mode (just like the mundane mode), entry and exit
# doors are always in the middle of the corresponding wall. We should check if the input data
# respects this assumption. We may add a validation step to ensure this in the future.


@cache
def generic_dijkstra(room_name, start, finish, recursion):
    if recursion < 0:
        # No recursion, use mundane layout for pathfinding
        room = ROOMS[room_name]["mundane"]
        return shortest_path_length(room, DOOR_COORD[start], DOOR_COORD[finish])

    room = ROOMS[room_name]["recursive"]
    start_r, start_c = DOOR_COORD[start]
    finish_r, finish_c = DOOR_COORD[finish]

    state: state_type = (start_r, start_c, start)
    pq: list[tuple[int, state_type]] = [(0, state)]  # Priority queue
    best: dict[state_type, int] = {state: 0}  # Best known cost for each state

    while pq:
        cost, state = heapq.heappop(pq)
        r, c, dir = state
        room_name = room[r][c]

        # Dijkstra guard: skip states with worse cost than already found
        if best[state] < cost:
            continue

        # Goal check
        if (r, c) == (finish_r, finish_c):
            # Reached the goal cell, need to add the last leg from current
            # direction `dir` to `finish` door
            room_dist = generic_dijkstra(room_name, dir, finish, recursion - 1)
            if room_dist is None:
                return None
            else:
                return cost + room_dist

        for d, (dr, dc) in DIR.items():
            nr, nc = r + dr, c + dc

            # (1) check if allowed, skip if not
            if not (0 <= nr < size and 0 <= nc < size):
                continue

            room_dist = generic_dijkstra(room_name, dir, d, recursion - 1)
            if room_dist is None:  # travel direction not possible
                continue

            # (2) check against best already found for that next state
            ncost = cost + room_dist
            nstate = (nr, nc, OPPOSITE[d])
            nbest = best.get(nstate, float("inf"))
            if ncost < nbest:
                best[nstate] = ncost
            heapq.heappush(pq, (ncost, nstate))
    return None


result = generic_dijkstra("T", LEFT, RIGHT, 8)
if result is None:
    print("No path found")
else:
    # Subtract 1 to exclude the start cell from the path length
    print(result - 1)
