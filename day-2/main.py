# Useful imports
from collections import Counter, defaultdict

import pyaoc

# Placeholders to be filled when copying the template
PART = 2
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = 32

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


best_options = {
    w: sorted(WAYPOINTS, reverse=True, key=lambda x: distance(w, x)) for w in WAYPOINTS
}


# Method to solve the input stored in a given file name
def solve(filename: str) -> int:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        line = next(line.strip() for line in f)
    budget = defaultdict(lambda: 0, Counter(line))

    total = 0
    current = "r"
    while True:
        for candidate in best_options[current]:
            if budget[candidate] > 0:
                total += distance(current, candidate)
                budget[candidate] -= 1
                current = candidate

                break
        else:
            break

    return total


# Attempt to submit the current solve method
pyaoc.submit(solve, PART, DAY, YEAR, test_result=TEST_RESULT, test=True)
