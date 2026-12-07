#!/usr/bin/env python3

from collections import defaultdict

INTERESTING = ["1", "2", "2026"]


def build_square(first, second):
    # Start building the top row with the first two nodes
    row = [first, second]
    # Continue building the row until we reach a node with exactly 2 neighbors (corner)
    while True:
        next_list = [n for n in graph[row[-1]] if n not in row and len(graph[n]) < 4]
        assert len(next_list) == 1
        node = next_list[0]
        row.append(node)
        if len(graph[node]) == 2:
            break

    # Mark the locations of the interesting nodes
    locs = dict()
    for col_idx, node in enumerate(row):
        if node in INTERESTING:
            locs[node] = (0, col_idx)

    # Build the rest of the square based on the top row
    side_length = len(row)
    rows = [row]
    done = set(row)
    for row_idx in range(1, side_length):
        row = []
        for col_idx in range(side_length):
            next_set = graph[rows[-1][col_idx]] - done
            assert len(next_set) == 1
            node = next_set.pop()
            row.append(node)
            done.add(node)
            if node in INTERESTING:
                locs[node] = (row_idx, col_idx)
        rows.append(row)
    return locs


# Read the graph
graph = defaultdict(set)
with open(0) as f:
    for line in f:
        id, neighbors = line.strip().split("-")
        neighbors = neighbors.split(",")
        graph[id].update(neighbors)
        for neighbor in neighbors:
            graph[neighbor].add(id)


# Find the corner nodes (nodes with exactly 2 neighbors)
corners = [node for node, neighbors in graph.items() if len(neighbors) == 2]
assert len(corners) == 4

# We need to build the square, this can be done in 8 ways
# Determined by the choosen corner and one of its neighbors as the first two nodes in the square
for corner in corners:
    for neighbor in graph[corner]:
        # Build the square with this corner and neighbor
        locs = build_square(corner, neighbor)
        if (
            locs["1"][0] - locs["2"][0] == 47 - 29
            and locs["1"][1] - locs["2"][1] == 30 - 59
        ):
            x_2026 = locs["2026"][0] + 47 - locs["1"][0]
            y_2026 = locs["2026"][1] + 30 - locs["1"][1]
            print(f"{x_2026},{y_2026}")
            break
