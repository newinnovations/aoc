#!/usr/bin/env python3

from collections import defaultdict, deque

# Read the graph
graph = defaultdict(set)
with open(0) as f:
    for line in f:
        id, neighbors = line.strip().split("-")
        neighbors = neighbors.split(",")
        graph[id].update(neighbors)
        for neighbor in neighbors:
            graph[neighbor].add(id)


# Shortest distances from a start node to all other nodes using BFS
def distances_from(start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)
    return distances


all_distances = {node: distances_from(node) for node in graph}

# Center has the minimum of the maximum distances to all other nodes
max_distances = [(max(all_distances[node].values()), node) for node in all_distances]
center = min(max_distances)[1]
print(center)
