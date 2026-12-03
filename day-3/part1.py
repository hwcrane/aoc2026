# Useful imports
import math
from collections import defaultdict
from functools import cache

import numpy as np

# Placeholders to be filled when copying the template
PART = 1
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = 1


# Method to solve the input stored in a given file name
def solve(filename: str) -> int:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        lines = [line.strip() for line in f.readlines()]

    grid_rows: defaultdict[int, list[int]] = defaultdict(lambda: [])
    grid_cols: defaultdict[int, list[int]] = defaultdict(lambda: [])

    for i, row in enumerate(lines):
        for j, col in enumerate(row):
            if col == "#":
                grid_rows[i].append(j)
                grid_cols[j].append(i)
    total = 0

    for row_num, cols in grid_rows.items():
        for i, topleft in enumerate(cols):
            for j, topright in enumerate(cols[i + 1 :]):
                sidelength = topright - topleft
                if (row_num + sidelength) in grid_cols[topleft] and (row_num + sidelength) in grid_cols[topright]:
                    total += 1

    return total


if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
