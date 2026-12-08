# Useful imports
import pyaoc
import math
import numpy as np
from functools import cache
from collections import defaultdict

# Placeholders to be filled when copying the template
PART = 2
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = "edebcaac"

# Method to solve the input stored in a given file name
def solve(filename: str) -> str:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        lines = [line.strip() for line in f.readlines()]
    seed = lines[0].split()[1]
    start = int(lines[1].split()[2])
    length = int(lines[2].split()[2])

    start += 100_000_000_000_000

    password = seed
    N = 1

    while len(password) < start + length:
        password += password[N+-1:N+N-1][::-1]
        N += 1

    return password[start-1:start-1+length]

# Attempt to submit the current solve method
pyaoc.submit(
    solve, PART, DAY, YEAR, 
    test_result=TEST_RESULT,
    test=True
)
