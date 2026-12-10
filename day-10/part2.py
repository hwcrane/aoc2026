# Useful imports
import heapq
import math
from collections import defaultdict, deque
from functools import cache
from math import inf

import numpy as np
import scipy
from scipy.optimize import linear_sum_assignment

# Placeholders to be filled when copying the template
PART = 2
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = 11424

def next_states(map, state):
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    states = []
    for dx, dy in directions:
        state_to_add = []
        for rx, ry in state:
            if map[ry + dy][rx + dx] != "#":
                state_to_add.append((rx + dx, ry + dy))
            else:
                state_to_add.append((rx, ry))
        states.append(tuple(state_to_add))

    return states 

def cost(state, end):
    return max(
        (abs(ex - sx) + abs(ey - sy) for (ex, ey), (sx, sy) in zip(end, state)),
        default=0,
    )

def dijkatra(m, start, end):
    dists = defaultdict(lambda: math.inf)
    dists[start] = 0
    costs = defaultdict(lambda: math.inf)
    costs[start] = cost(start, end)
    black = set()
    heap = [(cost(start, end), start)]

    while heap:
        _, state = heapq.heappop(heap)
        if state not in black:
            black.add(state)
            if state == end:
                break

            for neighbor in next_states(m, state):
                dist_neighbour = dists[state] + 1
                cost_neightbour = cost(neighbor, end)
                if dist_neighbour + cost_neightbour < dists[neighbor] + costs[neighbor]:
                    dists[neighbor] = dist_neighbour
                    costs[neighbor] = cost_neightbour
                    heapq.heappush(heap, (dist_neighbour + cost_neightbour, neighbor))
    return dists[end] 

def dfs(m, start):
    queue = deque([start])
    distance = {start: 0}

    while queue:
        current = queue.popleft()
        for direction in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nxt = (current[0] + direction[0], current[1] + direction[1])
            if nxt not in distance and m[nxt[1]][nxt[0]] != "#":
                distance[nxt] = distance[current] + 1
                queue.append(nxt)
    return distance


# Method to solve the input stored in a given file name
def solve(filename: str) -> int:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        lines = [line.strip() for line in f.readlines()]

    maps = []

    current_map = []
    for line in lines:
        if line:
            current_map.append(line)
        else:
            maps.append(current_map)
            current_map = []
    maps.append(current_map)
    total = 1

    for m in maps:
        start_points = [
            (x, y)
            for y, line in enumerate(m)
            for x, value in enumerate(line)
            if value == "@"
        ]
        targets = [
            (x, y)
            for y, line in enumerate(m)
            for x, value in enumerate(line)
            if value == "S"
        ]

        targets_idx = {t: i for i, t in enumerate(targets)}

        costs = [[inf for _ in start_points] for _ in targets]

        for i, start in enumerate(start_points):
            results = dfs(m, start).items()

            for res, value in results:
                if res not in targets:
                    continue

                costs[targets_idx[res]][i] = value

        costs = np.array(costs)
        row_ind, col_ind = linear_sum_assignment(costs)

        target_state = tuple(targets)
        current_state = tuple(start_points)
        
        total *= dijkatra(m, current_state, target_state)




    return int(total)


if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
