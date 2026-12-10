"""Problem 1: the longest ski run down a mountain of m x n altitudes.

Usage: python ski.py ski-inputs/ski_input1.txt
       python ski.py < ski-inputs/ski_input1.txt           (Command Prompt, Git Bash, macOS, Linux)
       python ski.py ski-inputs/ski_input1.txt --show      (also print one longest run)

Input:  line 1 = m (rows), line 2 = n (columns), then m rows of n altitudes.
Output: one line, the length of the longest run (the number of cells on it
        minus one). Each step goes to one of the 8 neighbouring cells, and
        that cell must be strictly lower.
"""
import sys
from itertools import groupby

from shared_io import InputError, read_input, run, to_int

EXAMPLE = "python ski.py ski-inputs/ski_input1.txt"


def parse(data):
    """Return (m, n, altitudes): the grid as one flat list, row by row."""
    tokens = data.split()
    if len(tokens) < 2:
        raise InputError("the first two lines must be m (rows) and n (columns)")
    m = to_int(tokens[0], "m, the number of rows (line 1),")
    n = to_int(tokens[1], "n, the number of columns (line 2),")
    if m < 1 or n < 1:
        raise InputError(f"m and n must be at least 1, but they are {m} and {n}")
    if len(tokens) - 2 != m * n:
        raise InputError(f"a {m} x {n} mountain needs {m * n} altitudes, "
                         f"but the file has {len(tokens) - 2}")
    try:
        altitudes = list(map(int, tokens[2:]))
    except ValueError:
        for k, token in enumerate(tokens[2:]):
            to_int(token, f"the altitude in row {k // n + 1}, column {k % n + 1}")
    return m, n, altitudes


def run_lengths(m, n, altitudes):
    """Return (best, width): best[c] is the length of the longest run that starts at cell c.

    The mountain becomes a graph with one vertex per cell and an edge from each
    cell to each strictly lower neighbour. Every edge goes downhill, so there
    is no cycle, and ordering the cells from lowest to highest puts every edge's
    end before its start (a topological order). In that order,

        best[c] = 1 + max(best[d] for each lower neighbour d)    (0 if there is none)

    only uses values that are already final.

    The grid is stored as one flat list with a border of extra cells around it,
    so cell (i, j) is at index (i + 1) * width + (j + 1), width = n + 2, and its
    8 neighbours are always at the same offsets: no bounds checks are needed.
    Border cells and cells not processed yet hold -1. Cells of equal altitude
    are processed as one group and stored together afterwards, so when a cell is
    processed, every neighbour holding a value >= 0 is strictly lower. That
    makes the update a plain max of the 8 neighbours, with no comparisons.
    """
    width = n + 2
    altitude = [0] * ((m + 2) * width)
    for i in range(m):
        start = (i + 1) * width + 1
        altitude[start:start + n] = altitudes[i * n:(i + 1) * n]
    cells = [(i + 1) * width + j for i in range(m) for j in range(1, n + 1)]
    order = sorted(cells, key=altitude.__getitem__)      # lowest cells first

    best = [-1] * len(altitude)
    nw, north, ne, west = -width - 1, -width, -width + 1, -1
    east, sw, south, se = 1, width - 1, width, width + 1
    for _, same_altitude in groupby(order, key=altitude.__getitem__):
        group = list(same_altitude)
        lengths = [1 + max(best[c + nw], best[c + north], best[c + ne], best[c + west],
                           best[c + east], best[c + sw], best[c + south], best[c + se])
                   for c in group]
        for c, length in zip(group, lengths):
            best[c] = length
    return best, width


def longest_run(m, n, altitudes):
    """Return the length of the longest ski run (cells on it minus one)."""
    best, _ = run_lengths(m, n, altitudes)
    return max(best)


def one_longest_run(m, n, altitudes):
    """Return one longest run as a list of (row, column) cells, counted from 0.

    Start at a cell with the largest best value. From a cell with best = k > 0,
    some lower neighbour has best = k - 1 (that is where the value came from),
    so step to it, until a cell with best = 0 is reached.
    """
    best, width = run_lengths(m, n, altitudes)

    def altitude(c):
        return altitudes[(c // width - 1) * n + (c % width - 1)]

    offsets = (-width - 1, -width, -width + 1, -1, 1, width - 1, width, width + 1)
    c = max(range(len(best)), key=best.__getitem__)
    path = [c]
    while best[c] > 0:
        c = next(c + o for o in offsets
                 if best[c + o] == best[c] - 1 and altitude(c + o) < altitude(c))
        path.append(c)
    return [(c // width - 1, c % width - 1) for c in path]


def main():
    m, n, altitudes = parse(read_input(sys.argv[1:], EXAMPLE))
    if "--show" not in sys.argv[1:]:
        print(longest_run(m, n, altitudes))
        return
    path = one_longest_run(m, n, altitudes)
    print(len(path) - 1)
    print(f"One longest run ({len(path)} cells), as altitudes:")
    print("  " + " -> ".join(str(altitudes[i * n + j]) for i, j in path))
    print("at (row, column), counted from 1:")
    print("  " + " ".join(f"({i + 1},{j + 1})" for i, j in path))


if __name__ == "__main__":
    run(main)
