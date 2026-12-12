#!/usr/bin/env python3
"""Find the shortest left-to-right route through the recursively expanded workshop."""

from collections import deque
from functools import lru_cache
import heapq
import sys


SIDES = ("N", "E", "S", "W")
SIDE_INDEX = {side: i for i, side in enumerate(SIDES)}


def parse_rooms(text):
    lines = text.splitlines()
    rooms = {}
    i = 0
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        header = lines[i].strip()
        if not (header.startswith('Room "') and header.endswith('":')):
            raise ValueError(f"Expected room header on line {i + 1}: {header!r}")
        name = header[6]
        i += 1
        maps = []
        for _ in range(2):
            while i < len(lines) and not lines[i].strip():
                i += 1
            grid = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith("Room "):
                grid.append(lines[i].strip())
                i += 1
            if not grid or any(len(row) != len(grid) for row in grid):
                raise ValueError(f"Room {name!r} must have two nonempty square maps")
            maps.append(tuple(grid))
        recursive, mundane = maps
        if len(recursive) != len(mundane):
            raise ValueError(f"Room {name!r} has maps of different sizes")
        rooms[name] = (recursive, mundane)
    if not rooms:
        raise ValueError("No room definitions found")
    return rooms


def doorway_points(grid):
    n = len(grid)
    points = (
        [(0, c) for c in range(n) if grid[0][c] == "."],
        [(r, n - 1) for r in range(n) if grid[r][n - 1] == "."],
        [(n - 1, c) for c in range(n) if grid[n - 1][c] == "."],
        [(r, 0) for r in range(n) if grid[r][0] == "."],
    )
    if any(len(side) != 1 for side in points):
        raise ValueError("Each mundane room must have exactly one doorway per side")
    return tuple(side[0] for side in points)


def mundane_distances(grid):
    n = len(grid)
    doors = doorway_points(grid)
    result = [[float("inf")] * 4 for _ in range(4)]
    for source, (sr, sc) in enumerate(doors):
        distance = [[-1] * n for _ in range(n)]
        distance[sr][sc] = 0
        queue = deque([(sr, sc)])
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r - 1, c), (r, c + 1), (r + 1, c), (r, c - 1)):
                if (0 <= nr < n and 0 <= nc < n and grid[nr][nc] == "."
                        and distance[nr][nc] < 0):
                    distance[nr][nc] = distance[r][c] + 1
                    queue.append((nr, nc))
        for target, (r, c) in enumerate(doors):
            if distance[r][c] >= 0:
                result[source][target] = distance[r][c]
    return tuple(tuple(row) for row in result)


def combine_rooms(recursive, child_distances):
    """Compress one recursive map to distances between its four outer sides."""
    n = len(recursive)
    side_nodes = 4 * n * n
    graph = [[] for _ in range(side_nodes + 4)]

    def connect(a, b, cost):
        graph[a].append((b, cost))
        graph[b].append((a, cost))

    def port_node(r, c, side):
        return (r * n + c) * 4 + side

    for r in range(n):
        for c in range(n):
            matrix = child_distances[recursive[r][c]]
            base = (r * n + c) * 4
            for a in range(4):
                for b in range(a + 1, 4):
                    cost = matrix[a][b]
                    if cost != float("inf"):
                        connect(base + a, base + b, cost)
            if c + 1 < n:
                connect(port_node(r, c, SIDE_INDEX["E"]),
                        port_node(r, c + 1, SIDE_INDEX["W"]), 1)
            if r + 1 < n:
                connect(port_node(r, c, SIDE_INDEX["S"]),
                        port_node(r + 1, c, SIDE_INDEX["N"]), 1)

    for side in range(4):
        boundary = side_nodes + side
        if side == SIDE_INDEX["N"]:
            cells = ((0, c, side) for c in range(n))
        elif side == SIDE_INDEX["E"]:
            cells = ((r, n - 1, side) for r in range(n))
        elif side == SIDE_INDEX["S"]:
            cells = ((n - 1, c, side) for c in range(n))
        else:
            cells = ((r, 0, side) for r in range(n))
        for r, c, cell_side in cells:
            connect(boundary, port_node(r, c, cell_side), 0)

    answer = []
    for source in range(4):
        distances = [float("inf")] * len(graph)
        distances[side_nodes + source] = 0
        queue = [(0, side_nodes + source)]
        while queue:
            cost, node = heapq.heappop(queue)
            if cost != distances[node]:
                continue
            for neighbor, edge_cost in graph[node]:
                candidate = cost + edge_cost
                if candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    heapq.heappush(queue, (candidate, neighbor))
        answer.append(tuple(distances[side_nodes + target] for target in range(4)))
    return tuple(answer)


def solve(text, expansions=8):
    rooms = parse_rooms(text)
    size = len(next(iter(rooms.values()))[0])
    for name, (recursive, mundane) in rooms.items():
        if len(recursive) != size or any(len(row) != size for row in recursive):
            raise ValueError(f"Room {name!r} has an inconsistent recursive map size")
        if any(set(row) - rooms.keys() for row in recursive):
            raise ValueError(f"Room {name!r} references an undefined room")
        if any(set(row) - {"#", "."} for row in mundane):
            raise ValueError(f"Room {name!r} has invalid mundane-map characters")

    base = {name: mundane_distances(mundane) for name, (_, mundane) in rooms.items()}

    @lru_cache(maxsize=None)
    def distances(name, level):
        if level == 0:
            return base[name]
        recursive = rooms[name][0]
        child = {char: distances(char, level - 1) for row in recursive for char in row}
        return combine_rooms(recursive, child)

    if "T" not in rooms:
        raise ValueError('Missing starting room "T"')
    return int(distances("T", expansions + 1)[SIDE_INDEX["W"]][SIDE_INDEX["E"]])


if __name__ == "__main__":
    expansion_count = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    print(solve(sys.stdin.read(), expansion_count))
