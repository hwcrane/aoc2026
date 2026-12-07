# Useful imports
import math
import numpy as np
from functools import cache
from collections import defaultdict, deque

# Placeholders to be filled when copying the template
PART = 2
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = "12,22"


def dfs(graph, start):
    distance = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbour in graph[node]:
            if neighbour not in distance:
                distance[neighbour] = distance[node] + 1
                queue.append(neighbour)
    return distance


# Method to solve the input stored in a given file name
def solve(filename: str) -> int:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        lines = [line.strip() for line in f.readlines()]

    if "test" in filename:
        TARGET = 7
        anchors = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
    else:
        TARGET = 2026
        anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    adjacent = defaultdict(lambda: [])

    for line in lines:
        start, connections = line.split("-")
        connections = list(map(int, connections.split(",")))
        start = int(start)

        for conn in connections:
            adjacent[start].append(conn)
            adjacent[conn].append(start)

    corners = [n for n in adjacent if len(adjacent[n]) == 2]
    distances = [dfs(adjacent, n) for n in corners]

    c1 = corners[0]
    d1 = distances[0]

    c2 = min(corners[1:], key=lambda c: d1[c])
    d2 = distances[corners.index(c2)]

    side = int(math.isqrt(len(adjacent))) - 1
    grid = {c1: (0, 0), c2: (0, side)}

    for node in [1, 2, 3, TARGET]:
        if node in grid:
            continue

        distance1 = d1[node]
        distance2 = d2[node]

        x = (distance1 + distance2 - side) // 2
        y = (distance1 - distance2 + side) // 2
        grid[node] = (x, y)

    A = np.array([[*grid[n], 1] for n in anchors])
    B = np.array([anchors[n] for n in anchors])
    M = np.linalg.solve(A, B)

    x, y = np.array([*grid[TARGET], 1]) @ M
    print(x, y)
    return f"{round(x)},{round(y)}" 


if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
