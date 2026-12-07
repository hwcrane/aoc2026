# Useful imports
import math
import numpy as np
from functools import cache
from collections import defaultdict, deque

# Placeholders to be filled when copying the template
PART = 1
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = 6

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

    adjacent = defaultdict(lambda: [])

    for line in lines:
        start, connections = line.split("-")
        connections = list(map(int, connections.split(",")))
        start = int(start)

        for conn in connections:
            adjacent[start].append(conn)
            adjacent[conn].append(start)

    distances = [dfs(adjacent, n)for n in adjacent if len(adjacent[n]) == 2]

    results = []
    for node in adjacent:
        dists = {d[node] for d in distances}
        if len(dists) == 1:
            results.append(node)
    print(results)

    if len(results) == 1:
        return results.pop()

    return None

if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
