from collections import deque
from heapq import heappop, heappush
import sys

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def minimum_instructions(region):
    grid = region.splitlines()
    positions = [
        (row, column)
        for row, line in enumerate(grid)
        for column, tile in enumerate(line)
        if tile in ".S@"
    ]
    cell_at = {position: index for index, position in enumerate(positions)}
    neighbors = [
        [
            cell_at.get((row + delta_row, column + delta_column), -1)
            for delta_row, delta_column in DIRECTIONS
        ]
        for row, column in positions
    ]
    robots = [
        cell_at[(row, column)]
        for row, line in enumerate(grid)
        for column, tile in enumerate(line)
        if tile == "@"
    ]
    shelters = [
        cell_at[(row, column)]
        for row, line in enumerate(grid)
        for column, tile in enumerate(line)
        if tile == "S"
    ]
    if len(robots) != len(shelters):
        raise ValueError("each region must have the same number of robots and shelters")

    start = sum(1 << robot for robot in robots)
    goal = sum(1 << shelter for shelter in shelters)
    robot_count = len(robots)

    move_ranks = []
    for delta_row, delta_column in DIRECTIONS:
        order = sorted(
            range(len(positions)),
            key=lambda index: positions[index][0] * delta_row
            + positions[index][1] * delta_column,
            reverse=True,
        )
        ranks = [0] * len(positions)
        for rank, index in enumerate(order):
            ranks[index] = rank
        move_ranks.append(ranks)

    def move(state, direction):
        occupied = []
        remaining = state
        while remaining:
            bit = remaining & -remaining
            occupied.append(bit.bit_length() - 1)
            remaining ^= bit
        occupied.sort(key=move_ranks[direction].__getitem__)

        moving = 0
        for index in occupied:
            destination = neighbors[index][direction]
            if destination < 0:
                continue
            destination_bit = 1 << destination
            if not state & destination_bit or moving & destination_bit:
                moving |= 1 << index

        if not moving:
            return state
        arrivals = 0
        remaining = moving
        while remaining:
            bit = remaining & -remaining
            index = bit.bit_length() - 1
            arrivals |= 1 << neighbors[index][direction]
            remaining ^= bit
        return (state ^ moving) | arrivals

    distance_to_shelter = [float("inf")] * len(positions)
    queue = deque()
    for shelter in shelters:
        distance_to_shelter[shelter] = 0
        queue.append(shelter)
    while queue:
        current = queue.popleft()
        for neighbor in neighbors[current]:
            if neighbor >= 0 and distance_to_shelter[neighbor] == float("inf"):
                distance_to_shelter[neighbor] = distance_to_shelter[current] + 1
                queue.append(neighbor)

    def heuristic(state):
        distances = []
        remaining = state
        while remaining:
            bit = remaining & -remaining
            distances.append(distance_to_shelter[bit.bit_length() - 1])
            remaining ^= bit
        if any(distance == float("inf") for distance in distances):
            return float("inf")
        return max(max(distances), (sum(distances) + robot_count - 1) // robot_count)

    initial_h = heuristic(start)
    frontier = [(initial_h, -initial_h, 0, start)]
    best_cost = {start: 0}

    while frontier:
        _, _, cost, state = heappop(frontier)
        if best_cost.get(state) != cost:
            continue
        if state == goal:
            return cost

        for direction in range(len(DIRECTIONS)):
            next_state = move(state, direction)
            if next_state == state:
                continue
            next_cost = cost + 1
            if next_cost >= best_cost.get(next_state, float("inf")):
                continue
            best_cost[next_state] = next_cost
            estimate = heuristic(next_state)
            heappush(
                frontier,
                (next_cost + estimate, -estimate, next_cost, next_state),
            )

    raise ValueError("no broadcast instruction sequence reaches all shelters")


def solve(text):
    regions = [region for region in text.strip().split("\n\n") if region]
    return [minimum_instructions(region) for region in regions]


if __name__ == "__main__":
    values = solve(sys.stdin.read())
    product = 1
    for value in values:
        product *= value
    print(product)
