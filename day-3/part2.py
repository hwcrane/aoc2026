# Useful imports
from itertools import product
from itertools import combinations
import math
from collections import defaultdict
from functools import cache

import numpy as np

# Placeholders to be filled when copying the template
PART = 2
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = 5


# Method to solve the input stored in a given file name
def solve(filename: str) -> int:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        lines = [line.strip() for line in f.readlines()]

    points = [(x, y) for x, y in product(range(len(lines)), range(len(lines[0]))) if lines[y][x] == '#']

    total = 0
    for px, py in points:
        for ox, oy in points:
            dx = ox - px
            dy = oy - py
            if dx > 0 and dy <= 0:
                if (px + dy, py - dx) in points and (ox + dy, oy - dx) in points:
                    total += 1

    return total


if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
