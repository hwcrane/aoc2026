# Useful imports
from itertools import product
import fnmatch
import math
from collections import defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement

import numpy as np

# Placeholders to be filled when copying the template
PART = 1
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = 16


def is_valid(line, attempt, question_options):
    questions = [i for i, c in enumerate(line) if c == "?"]

    for option in product(question_options, repeat=len(questions)):
        replaced_attempt = "".join(
            option[questions.index(i)] if i in questions else c for i, c in enumerate(attempt)
        )
        # print(option, replaced_attempt)
        full = (replaced_attempt * math.ceil(len(line) / len(replaced_attempt)))[
            : len(line)
        ]
        if fnmatch.fnmatch(full, line):
            return True
    return False


# Method to solve the input stored in a given file name
def solve(filename: str) -> int:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        lines = [line.strip() for line in f.readlines()]

    total = 0
    for line in lines:
        if len(set(line)) == 1:
            total += 1 
            continue

        question_options = set(line).difference("?")

        for repeat_len in range(1, len(line) + 1):
            attempt = line[:repeat_len]
            if is_valid(line, attempt, question_options):
                print(repeat_len)
                total += repeat_len
                break

    return total


if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
