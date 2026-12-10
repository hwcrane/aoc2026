# Useful imports
import math
from collections import defaultdict, deque
from functools import cache
from math import inf

import numpy as np
import pyaoc
import scipy
from scipy.optimize import linear_sum_assignment

# Placeholders to be filled when copying the template
PART = 2
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = None


def dfs(map, start):
    queue = deque([start])
    distance = {start: 0}

    while queue:
        current = queue.popleft()
        for direction in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nxt = (current[0] + direction[0], current[1] + direction[1])
            if nxt not in distance and map[nxt[1]][nxt[0]] != "#":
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

        total *= costs[row_ind, col_ind].sum()

    return int(total)


# Attempt to submit the current solve method
pyaoc.submit(solve, PART, DAY, YEAR, test_result=TEST_RESULT, test=True)

