from collections import defaultdict, deque
import sys


ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TARGET = 2026


def build_graph(lines):
    graph = defaultdict(set)
    for line in lines:
        line = line.strip()
        if not line:
            continue
        node, neighbors = line.split("-")
        node = int(node)
        graph[node]
        for neighbor in map(int, neighbors.split(",")):
            graph[node].add(neighbor)
            graph[neighbor].add(node)
    return graph


def distances_from(graph, start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)
    return distances


def solve(graph, anchors, target=TARGET):
    corners = [node for node, neighbors in graph.items() if len(neighbors) == 2]
    origin = corners[0]
    from_origin = distances_from(graph, origin)
    other_corners = [corner for corner in corners if corner != origin]
    side_length = max(from_origin[corner] for corner in other_corners) // 2
    axis_corners = [corner for corner in other_corners if from_origin[corner] == side_length]
    along_x, along_y = axis_corners

    from_x_corner = distances_from(graph, along_x)
    from_y_corner = distances_from(graph, along_y)
    local = {
        node: (
            (from_origin[node] - from_x_corner[node] + side_length) // 2,
            (from_origin[node] - from_y_corner[node] + side_length) // 2,
        )
        for node in graph
    }

    anchor = next(iter(anchors))
    anchor_u, anchor_v = local[anchor]
    target_x, target_y = anchors[anchor]
    orientations = []
    for swap_axes in (False, True):
        for sign_x in (-1, 1):
            for sign_y in (-1, 1):
                u, v = (anchor_v, anchor_u) if swap_axes else (anchor_u, anchor_v)
                offset_x = target_x - sign_x * u
                offset_y = target_y - sign_y * v
                if all(
                    (
                        offset_x + sign_x * (local[node][1] if swap_axes else local[node][0]),
                        offset_y + sign_y * (local[node][0] if swap_axes else local[node][1]),
                    )
                    == coordinates
                    for node, coordinates in anchors.items()
                ):
                    orientations.append((swap_axes, sign_x, sign_y, offset_x, offset_y))

    if len(orientations) != 1:
        raise ValueError(f"Expected one grid orientation, found {len(orientations)}")

    swap_axes, sign_x, sign_y, offset_x, offset_y = orientations[0]
    u, v = local[target]
    if swap_axes:
        u, v = v, u
    return offset_x + sign_x * u, offset_y + sign_y * v


def main():
    graph = build_graph(sys.stdin)
    x, y = solve(graph, ANCHORS)
    print(f"{x},{y}")


if __name__ == "__main__":
    main()
