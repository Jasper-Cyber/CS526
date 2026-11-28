"""Input and output shared by the four sorting programs (Problems 1 and 2).

Each program passes its own sort function to run(), which reads the integers
from the file named on the command line, prints them in file order, sorts
them, and prints the sorted values.
"""
import sys

LINE_WIDTH = 80              # keep every printed row within a standard 80-column terminal


def fail(message):
    """Print an error message and stop with exit code 1 (instead of a Python traceback)."""
    print(f"Error: {message}")
    sys.exit(1)


def read_integers(path, non_negative=False):
    """Return the integers in the file, one per line, in file order. Blank lines are ignored.

    Stops with an error message if the file cannot be read, a line is not a
    single integer, or (with non_negative=True) a value is below 0.
    """
    try:
        with open(path, encoding="utf-8-sig") as f:
            lines = f.read().splitlines()
    except OSError as error:
        fail(f"cannot read {path}: {error.strerror}")

    values = []
    for number, line in enumerate(lines, start=1):
        text = line.strip()
        if not text:
            continue
        try:
            value = int(text)
        except ValueError:
            fail(f"line {number} of {path} is not an integer: {text!r}")
        if non_negative and value < 0:
            fail(f"line {number} of {path} is {value}, but radix sort needs values of 0 or more")
        values.append(value)
    return values


def print_values(title, values):
    """Print a title, then the values right-aligned in columns, as many per row as fit."""
    print(title)
    if not values:
        print("(no values)")
        return
    width = max(len(str(value)) for value in values)
    per_row = max(1, (LINE_WIDTH + 1) // (width + 1))     # each value takes width + 1 space
    for start in range(0, len(values), per_row):
        row = values[start:start + per_row]
        print(" ".join(f"{value:>{width}}" for value in row))


def run(algorithm_name, sort_function, non_negative=False):
    """Read the file named on the command line, print its values, sort them and print the result.

    sort_function takes the list of values and returns the sorted list. It
    receives a copy, so the input values can still be printed unchanged.
    """
    if len(sys.argv) != 2:
        program = sys.argv[0]
        fail(f"give exactly one input file, for example:  python {program} sorting/small.txt")
    path = sys.argv[1]
    values = read_integers(path, non_negative)

    print(f"{algorithm_name}: {path} ({len(values)} values)")
    print()
    print_values("Input values (in file order):", values)
    print()
    print_values("Sorted values:", sort_function(list(values)))
