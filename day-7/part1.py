# Useful imports
import math
import numpy as np
from functools import cache
from collections import defaultdict, deque
from graphlib import TopologicalSorter

# Placeholders to be filled when copying the template
PART = 1
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = "10185,13797"

# Method to solve the input stored in a given file name
def solve(filename: str) -> int:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        lines = [line.strip() for line in f.readlines()]

    IS_AT = 0
    IS_FROM = 1
    IS_BETWEEN = 2

    instructions = {}
    dependencies = defaultdict(lambda: [])

    for line in lines:
        parts = line.split()
        if parts[1:3] == ["is", "at"]:
            instructions[parts[0]] = (IS_AT, parts[3])
        elif parts[3] == 'from':
            instructions[parts[0]] = (IS_FROM, parts[4], parts[2])
            dependencies[parts[0]] = [parts[4]]
        else:
            instructions[parts[0]] = (IS_BETWEEN, parts[3], parts[5])
            dependencies[parts[0]] = [parts[3], parts[5]]

    queue = deque(["SHOVEL"])
    in_scope = set(["SHOVEL"])
    while queue:
        current = queue.popleft()
        children = dependencies[current]
        for child in children:
            queue.append(child)
            in_scope.add(child)


    locations = {}

    for item in TopologicalSorter(dependencies).static_order():
        if item not in in_scope: 
            continue

        if instructions[item][0] == IS_AT:
            locations[item] = tuple(map(int, instructions[item][1].split(",")))
        elif instructions[item][0] == IS_FROM:
            offset = tuple(map(int, instructions[item][2].split(",")))
            other = locations[instructions[item][1]]
            locations[item] = (other[0] + offset[0], other[1] + offset[1])
        else:
            start = locations[instructions[item][1]]
            end = locations[instructions[item][2]]
            locations[item] = ((start[0] + end[0]) // 2, (start[1] + end[1]) // 2)
    
    return f"{locations["SHOVEL"][0]},{locations["SHOVEL"][1]}"

if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
