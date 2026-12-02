# Useful imports
import math
from functools import cache

from itertools import product
import numpy as np

# Placeholders to be filled when copying the template
PART = 1
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = 16

WAYPOINTS = "roygbv"
mappings = {w: WAYPOINTS.index(w) for w in WAYPOINTS}
def distance(start, end):
    s = mappings[start]
    e = mappings[end]
    if s == e:
        return 6
    if s < e:
        return e - s
    return (6 - s) + e

# Method to solve the input stored in a given file name
def solve(filename: str) -> int:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        line = [line.strip() for line in f.readlines()][0]

    current = 'r'
    total = 0
    for waypoint in line:
        total += distance(current, waypoint)
        current = waypoint


    return total


if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
