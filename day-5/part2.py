# Useful imports
import itertools
import re
import math
import numpy as np
from functools import cache
from collections import defaultdict

# Placeholders to be filled when copying the template
PART = 2
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = 35332647


def append(n: int, a: int) -> int:
    return n * 10 + a


def multiply(n: int, a: int) -> int:
    return n * a


def divide(n: int, a: int) -> int:
    return n // a


def replace(n: int, a: int, b: int) -> int:
    return int(str(n).replace(str(a), str(b)))


def octal(n: int) -> int:
    return int(oct(n)[2:])


def bksp(n: int) -> int:
    return n // 10


# Method to solve the input stored in a given file name
def solve(filename: str) -> int:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        line = [line.strip() for line in f.readlines()][0]
    NUM = re.compile(r"^(\*|/)?(\d+)(?:->(\d+))?$")
    buttons = []
    for button in line.split():
        inner = button[1:-1]
        match inner:
            case "oct":
                buttons.append((octal, button))
            case "bksp":
                buttons.append((bksp, button))
            case _ if matched := NUM.fullmatch(inner):
                prefix, a, b = matched.groups()
                print(prefix, a, b)
                match (prefix, b):
                    case (None, None):
                        buttons.append((lambda n, a=int(a): append(n, a), button))
                    case ("*", None):
                        buttons.append((lambda n, a=int(a): multiply(n, a), button))
                    case ("/", None):
                        buttons.append((lambda n, a=int(a): divide(n, a), button))
                    case (_, b):
                        buttons.append((lambda n, a=int(a), b=int(b): replace(n, a, b), button))

    results = {0}

    while True:
        to_add = set()
        for button1, name2 in buttons:
            for result in results:
                new = button1(result)
                if len(str(new)) <= 4 and new not in results and new not in to_add:
                    to_add.add(button1(result))
        if to_add:
            results = results.union(to_add)
        else:
            break



    return sum(results)


if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
