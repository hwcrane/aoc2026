# Useful imports
from itertools import product
import fnmatch
import math
from collections import defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement

import numpy as np

# Placeholders to be filled when copying the template
PART = 2
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = 29



# Method to solve the input stored in a given file name
def solve(filename: str) -> int:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        line = "".join([line.strip() for line in f.readlines()])

    total = 0
    for n in range(1, len(line) + 1):
        valid = True
        for i in range(n):
            if len(set(line[i::n]).difference("?")) > 1:
                valid = False
                break
        if valid:
            total = n
            break

    return total


if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
