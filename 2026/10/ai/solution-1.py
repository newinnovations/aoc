from collections import deque
from functools import lru_cache
import sys


def shortest_distances(grid, start):
    height = len(grid)
    width = len(grid[0])
    distances = {start: 0}
    queue = deque([start])

    while queue:
        row, column = queue.popleft()
        for next_row, next_column in (
            (row - 1, column),
            (row + 1, column),
            (row, column - 1),
            (row, column + 1),
        ):
            position = (next_row, next_column)
            if (
                0 <= next_row < height
                and 0 <= next_column < width
                and grid[next_row][next_column] in ".S@"
                and position not in distances
            ):
                distances[position] = distances[(row, column)] + 1
                queue.append(position)
    return distances


def minimum_instructions(region):
    grid = region.splitlines()
    robots = [
        (row, column)
        for row, line in enumerate(grid)
        for column, tile in enumerate(line)
        if tile == "@"
    ]
    shelters = [
        (row, column)
        for row, line in enumerate(grid)
        for column, tile in enumerate(line)
        if tile == "S"
    ]
    if len(robots) != len(shelters):
        raise ValueError("each region must have the same number of robots and shelters")

    costs = [
        [shortest_distances(grid, robot).get(shelter) for shelter in shelters]
        for robot in robots
    ]
    count = len(robots)

    @lru_cache(maxsize=None)
    def assign(robot_index, used_shelters):
        if robot_index == count:
            return 0
        best = float("inf")
        for shelter_index, distance in enumerate(costs[robot_index]):
            if distance is not None and not (used_shelters >> shelter_index) & 1:
                best = min(
                    best,
                    distance
                    + assign(robot_index + 1, used_shelters | (1 << shelter_index)),
                )
        return best

    result = assign(0, 0)
    if result == float("inf"):
        raise ValueError("not all robots can reach distinct shelters")
    return result


def solve(text):
    regions = [region for region in text.strip().split("\n\n") if region]
    return [minimum_instructions(region) for region in regions]


if __name__ == "__main__":
    values = solve(sys.stdin.read())
    product = 1
    for value in values:
        product *= value
    print(product)
