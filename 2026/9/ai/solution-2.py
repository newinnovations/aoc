#!/usr/bin/env python3
"""Complete the trace board as one circuit and sum its print time."""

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
SHAPE_VALUES = tuple(SHAPES.values())
BASE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = ((-1, 0, N, S), (0, 1, E, W), (1, 0, S, N), (0, -1, W, E))
ABSENT = 1

# Domain lookup tables keep the propagation loop small.
FILTER = [[0] * 4 for _ in range(4)]
PRESENCE = [[0] * 4 for _ in range(64)]
for direction_index, (_, _, direction, _) in enumerate(DIRECTIONS):
    for allowed in (ABSENT, 2, 3):
        for option, shape in enumerate(SHAPE_VALUES):
            if allowed & (2 if shape & direction else ABSENT):
                FILTER[direction_index][allowed] |= 1 << option
for domain in range(1, 64):
    for direction_index, (_, _, direction, _) in enumerate(DIRECTIONS):
        for option, shape in enumerate(SHAPE_VALUES):
            if domain & (1 << option):
                PRESENCE[domain][direction_index] |= 2 if shape & direction else ABSENT


def solve(board):
    height = len(board)
    width = len(board[0])
    if any(len(row) != width for row in board):
        raise ValueError("board must be rectangular")

    domains = bytearray(height * width)
    active = 0
    for r, row in enumerate(board):
        for c, tile in enumerate(row):
            index = r * width + c
            if tile == "#":
                continue
            active += 1
            if tile == ".":
                domains[index] = (1 << len(SHAPE_VALUES)) - 1
            elif tile in SHAPES:
                domains[index] = 1 << SHAPE_VALUES.index(SHAPES[tile])
            else:
                raise ValueError(f"unexpected tile {tile!r}")

    if active < 4:
        raise ValueError("a circuit requires at least four trace tiles")

    neighbors = [[] for _ in domains]
    for r in range(height):
        for c in range(width):
            index = r * width + c
            if not domains[index]:
                continue
            for direction_index, (dr, dc, _, _) in enumerate(DIRECTIONS):
                nr, nc = r + dr, c + dc
                if 0 <= nr < height and 0 <= nc < width and domains[nr * width + nc]:
                    neighbors[index].append((nr * width + nc, direction_index))
                else:
                    domains[index] &= FILTER[direction_index][ABSENT]
            if not domains[index]:
                raise ValueError(f"no valid shape at row {r + 1}, column {c + 1}")
    def propagate(current, pending):
        queue = deque(pending)
        queued = bytearray(len(current))
        for index in queue:
            queued[index] = 1
        while queue:
            index = queue.popleft()
            queued[index] = 0
            domain = current[index]
            for neighbor, direction_index in neighbors[index]:
                # A connection must be present on both sides, or absent on both.
                allowed = PRESENCE[domain][direction_index]
                opposite_index = (direction_index + 2) % 4
                narrowed = current[neighbor] & FILTER[opposite_index][allowed]
                if not narrowed:
                    return False
                if narrowed != current[neighbor]:
                    current[neighbor] = narrowed
                    if not queued[neighbor]:
                        queue.append(neighbor)
                        queued[neighbor] = 1
        return True

    def has_premature_cycle(current):
        parent = list(range(len(current)))
        sizes = [1] * len(current)

        def find(index):
            while parent[index] != index:
                parent[index] = parent[parent[index]]
                index = parent[index]
            return index

        for index, domain in enumerate(current):
            if not domain:
                continue
            r, c = divmod(index, width)
            for direction_index in (1, 2):  # east and south only
                if not PRESENCE[domain][direction_index] == 2:
                    continue
                neighbor, _ = neighbors_for(index, direction_index, r, c)
                if neighbor < 0 or PRESENCE[current[neighbor]][(direction_index + 2) % 4] != 2:
                    return True
                root_a, root_b = find(index), find(neighbor)
                if root_a == root_b:
                    if sizes[root_a] != active:
                        return True
                    return False
                if sizes[root_a] < sizes[root_b]:
                    root_a, root_b = root_b, root_a
                parent[root_b] = root_a
                sizes[root_a] += sizes[root_b]
        return False

    # Direction-specific neighbor lookup used for forced-edge cycle detection.
    def neighbors_for(index, direction_index, r, c):
        dr, dc, _, _ = DIRECTIONS[direction_index]
        nr, nc = r + dr, c + dc
        if 0 <= nr < height and 0 <= nc < width:
            return nr * width + nc, direction_index
        return -1, direction_index

    def search(current, pending):
        if not propagate(current, pending) or has_premature_cycle(current):
            return None

        branch_index = -1
        smallest_domain = 7
        for index, domain in enumerate(current):
            if domain:
                size = domain.bit_count()
                if 1 < size < smallest_domain:
                    smallest_domain = size
                    branch_index = index

        if branch_index < 0:
            return current

        domain = current[branch_index]
        for option in range(len(SHAPE_VALUES)):
            choice = 1 << option
            if domain & choice:
                candidate = bytearray(current)
                candidate[branch_index] = choice
                result = search(candidate, (branch_index,))
                if result is not None:
                    return result
        return None

    # Initialize arc consistency before branching.
    result = search(domains, (i for i, domain in enumerate(domains) if domain))
    if result is None:
        raise ValueError("no single-circuit completion exists")

    total = 0
    for r, row in enumerate(board):
        for c, tile in enumerate(row):
            index = r * width + c
            if not result[index]:
                continue
            shape = SHAPE_VALUES[result[index].bit_length() - 1]
            tile = next(char for char, bits in SHAPES.items() if bits == shape)
            total += BASE_TIMES[tile] * (1 + r + 1000 * c)
    return total


def main():
    board = [line.strip() for line in sys.stdin if line.strip()]
    if not board:
        raise ValueError("empty board")
    print(solve(board))


if __name__ == "__main__":
    main()
