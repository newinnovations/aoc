from collections import defaultdict, deque
import sys


def main():
    graph = defaultdict(set)
    for line in sys.stdin:
        node, neighbors = line.strip().split("-")
        node = int(node)
        graph[node]
        for neighbor in map(int, neighbors.split(",")):
            graph[node].add(neighbor)
            graph[neighbor].add(node)

    best_eccentricity = None
    center = None
    for start in graph:
        distances = {start: 0}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in distances:
                    distances[neighbor] = distances[node] + 1
                    queue.append(neighbor)

        eccentricity = max(distances.values())
        if best_eccentricity is None or eccentricity < best_eccentricity:
            best_eccentricity = eccentricity
            center = start

    print(center)


if __name__ == "__main__":
    main()
