# Useful imports
import math
import numpy as np
from functools import cache
from collections import defaultdict, deque
from graphlib import TopologicalSorter
import sympy as sp


# Placeholders to be filled when copying the template
PART = 2
DAY = None
YEAR = None

# The expected result from the test input, if using a test input
TEST_RESULT = None


class Symbols(dict):
    def __missing__(self, name):
        self[name] = sp.Symbol(name)
        return self[name]


# Method to solve the input stored in a given file name
def solve(filename: str) -> str:
    # --- SOLUTION CODE ---
    with open(filename) as f:
        lines = [line.strip() for line in f.readlines()]

    symbols = Symbols()
    equations = []

    for line in lines:
        parts = line.split()
        if parts[1:3] == ["is", "at"]:
            x, y = map(int, parts[3].split(","))
            equations.append(symbols[parts[0]] - (x + y * sp.I))
        elif parts[3] == "from":
            x, y = map(int, parts[2].split(","))
            equations.append(symbols[parts[0]] - symbols[parts[4]] - (x + y * sp.I))
        else:
            equations.append(
                2 * symbols[parts[0]] - symbols[parts[3]] - symbols[parts[5]]
            )

    solution = dict(
        zip(
            symbols.values(), next(iter(sp.linsolve(equations, list(symbols.values()))))
        )
    )

    return f"{sp.re(solution[symbols['X']])},{sp.im(solution[symbols['X']])}"


if __name__ == "__main__":
    print(f"Test solution: {solve('test.txt')}")
    print(f"Actual solution: {solve('input.txt')}")
