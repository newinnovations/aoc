#!/usr/bin/env python3
"""Deduce locally forced trace shapes and sum their print times."""

from collections import deque
import sys

# Direction bits, clockwise from north.
N, E, S, W = 1, 2, 4, 8
SHAPES = {
    "|": N | S,
    "-": E | W,
    "F": E | S,
    "7": S | W,
    "L": N | E,
    "J": N | W,
}
BASE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = ((-1, 0, N, S), (0, 1, E, W), (1, 0, S, N), (0, -1, W, E))
ALL_SHAPES = tuple(SHAPES.values())
ALL_OPTIONS = (1 << len(ALL_SHAPES)) - 1


def solve(board):
    height = len(board)
    width = len(board[0])
    if any(len(row) != width for row in board):
        raise ValueError("board must be rectangular")

    # Each domain is a bitset of possible two-connection shapes; # has no domain.
    domains = []
    for r, row in enumerate(board):
        for c, tile in enumerate(row):
            if tile == "#":
                domains.append(0)
            elif tile == ".":
                domains.append(ALL_OPTIONS)
            elif tile in SHAPES:
                domains.append(1 << ALL_SHAPES.index(SHAPES[tile]))
            else:
                raise ValueError(f"unexpected tile {tile!r}")

    # Board edges and obstructions cannot be connected to.
    for r in range(height):
        for c in range(width):
            idx = r * width + c
            if board[r][c] == "#":
                continue
            domain = domains[idx]
            for dr, dc, bit, _ in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if not (0 <= nr < height and 0 <= nc < width) or board[nr][nc] == "#":
                    domain = restrict(domain, bit, False)
            if not domain:
                raise ValueError(f"no valid shape at row {r + 1}, column {c + 1}")
            domains[idx] = domain

    # Enforce matching connections across every adjacent pair until stable.
    queue = deque(i for i, domain in enumerate(domains) if domain)
    queued = set(queue)
    while queue:
        idx = queue.popleft()
        queued.remove(idx)
        r, c = divmod(idx, width)
        for dr, dc, bit, opposite in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < height and 0 <= nc < width):
                continue
            neighbor = nr * width + nc
            neighbor_domain = domains[neighbor]
            if not neighbor_domain:
                continue

            neighbor_values = edge_values(neighbor_domain, opposite)
            domain = domains[idx]
            narrowed = 0
            for option, shape in enumerate(ALL_SHAPES):
                if domain & (1 << option) and (bool(shape & bit) in neighbor_values):
                    narrowed |= 1 << option
            if not narrowed:
                raise ValueError(f"inconsistent traces near row {r + 1}, column {c + 1}")
            if narrowed != domain:
                domains[idx] = narrowed
                for dr2, dc2, _, _ in DIRECTIONS:
                    r2, c2 = r + dr2, c + dc2
                    if 0 <= r2 < height and 0 <= c2 < width:
                        other = r2 * width + c2
                        if domains[other] and other not in queued:
                            queue.append(other)
                            queued.add(other)

    total = 0
    for r, row in enumerate(board):
        for c, tile in enumerate(row):
            if tile == "#":
                continue
            domain = domains[r * width + c]
            if domain.bit_count() == 1:
                option = domain.bit_length() - 1
                shape = ALL_SHAPES[option]
                shape_char = next(char for char, bits in SHAPES.items() if bits == shape)
                total += BASE_TIMES[shape_char] * (1 + r + 1000 * c)
    return total


def restrict(domain, direction, connected):
    result = 0
    for option, shape in enumerate(ALL_SHAPES):
        if domain & (1 << option) and bool(shape & direction) == connected:
            result |= 1 << option
    return result


def edge_values(domain, direction):
    values = set()
    for option, shape in enumerate(ALL_SHAPES):
        if domain & (1 << option):
            values.add(bool(shape & direction))
    return values


def main():
    board = [line.strip() for line in sys.stdin if line.strip()]
    if not board:
        raise ValueError("empty board")
    print(solve(board))


if __name__ == "__main__":
    main()
