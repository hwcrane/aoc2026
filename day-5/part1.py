# Useful imports
import itertools
import re
import math
import numpy as np
from functools import cache
from collections import defaultdict

# Placeholders to be filled when copying the template
PART = 1
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = 4268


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

    START = 0
    results = set()

    for (op1, name1), (op2, name2), (op3, name3) in itertools.product(buttons, repeat=3):
        result = op3(op2(op1(START)))
        results.add(result)
    for (op1, name1), (op2, name2) in itertools.product(buttons, repeat=2):
        result = op2(op1(START))
        # print(result, name1, name2)
        results.add(result)
    for (op1, name1) in buttons:
        result = op1(START)
        # print(result, name1)
        results.add(result)
    print(sorted(list(results)))
    print(sum(results))

    return sum(results)


if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
