"""Test all three problems: the assignment's rules, random tests, and every input file.

Usage: python run_tests.py

Each program is run on every input file in its folder, the same way as from a
terminal, and its output is saved as <folder>/output/<input>_<program>.txt
(overwritten on every run). Sorting results are checked without any library
sorting: the sorted values must never decrease and must be the same values as
the input. Stable matching results are compared with the supplied answer files
and checked for stability.
"""
import ast
import itertools
import os
import random
import re
import subprocess
import sys
import tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True   # do not leave a __pycache__ folder behind
import insertion_sort   # noqa: E402  (needs HERE on the import path first)
import merge_sort       # noqa: E402
import quick_sort       # noqa: E402
import radix_sort       # noqa: E402
import stable_matching  # noqa: E402

PROGRAMS = ["sort_io.py", "merge_sort.py", "quick_sort.py", "insertion_sort.py",
            "radix_sort.py", "stable_matching.py"]
BANNED_MODULES = {"heapq", "bisect", "queue"}

SORTERS = {   # program -> (function, folder of input files, needs non-negative values)
    "merge_sort.py": (merge_sort.merge_sort, "sorting", False),
    "quick_sort.py": (quick_sort.quick_sort, "sorting", False),
    "insertion_sort.py": (insertion_sort.insertion_sort, "sorting", False),
    "radix_sort.py": (radix_sort.radix_sort, "radix", True),
}

# (input file, answer file) in the marriage folder; the answers list the couples.
MARRIAGE_CASES = [
    ("assignment_example.txt", "assignment_example_ans.txt"),
    ("marraige_ten.txt", "Marriage_answers.txt#ten.txt"),
    ("marriage_hundred.txt", "hundred_ans.txt"),
    ("marraige_thousand.txt", "marriage_thousand_ans.txt"),
]

# Invalid stable-matching inputs: (description, file text, words the error message must contain).
VALID_TWO = "Adam Beth Cara\nDave Beth Cara\nBeth Dave Adam\nCara Adam Dave\n"
INVALID_MARRIAGE = [
    ("empty file", "\n\n", "empty"),
    ("n is a word", "two\n" + VALID_TWO, "positive integer"),
    ("n is 0", "0\n", "positive integer"),
    ("n is negative", "-2\n" + VALID_TWO, "positive integer"),
    ("too few person lines", "2\n" + VALID_TWO.rsplit("Cara", 1)[0].rsplit("\n", 1)[0] + "\n",
     "but there are 3"),
    ("too many person lines", "2\n" + VALID_TWO + "Cara Adam Dave\n", "but there are 5"),
    ("man listed twice", "2\nAdam Beth Cara\nAdam Beth Cara\nBeth Dave Adam\nCara Adam Dave\n",
     "more than once as a person among the men"),
    ("man's list too short", "2\nAdam Beth\nDave Beth Cara\nBeth Dave Adam\nCara Adam Dave\n",
     "lists 1 name,"),
    ("man lists a woman twice",
     "2\nAdam Beth Beth\nDave Beth Cara\nBeth Dave Adam\nCara Adam Dave\n",
     "lists Beth more than once"),
    ("man lists an unknown name",
     "2\nAdam Beth Zoe\nDave Beth Cara\nBeth Dave Adam\nCara Adam Dave\n",
     "not one of the women"),
    ("woman lists a woman", "2\nAdam Beth Cara\nDave Beth Cara\nBeth Dave Cara\nCara Adam Dave\n",
     "not one of the men"),
]


# ----- helpers ------------------------------------------------------------

def run(args):
    """Run a Python program from this folder; return (exit code, stdout + stderr).

    check=False: a crash must not stop the test run; it is reported as a FAIL.
    PYTHONDONTWRITEBYTECODE stops the programs leaving a __pycache__ folder.
    """
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    result = subprocess.run([sys.executable] + args, check=False,
                            capture_output=True, text=True, cwd=HERE, env=env)
    return result.returncode, result.stdout + result.stderr


def save_output(folder, input_name, program, output):
    out_dir = os.path.join(HERE, folder, "output")
    os.makedirs(out_dir, exist_ok=True)
    name = f"{os.path.splitext(input_name)[0]}_{os.path.splitext(program)[0]}.txt"
    with open(os.path.join(out_dir, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(output)
    return f"{folder}/output/{name}"


def is_non_decreasing(values):
    return all(values[k] <= values[k + 1] for k in range(len(values) - 1))


def sorted_correctly(original, result):
    """True if result never decreases and holds exactly the same values as original."""
    return is_non_decreasing(result) and Counter(result) == Counter(original)


def write_temp(text):
    """Write text to a temporary file and return its path (the caller deletes it)."""
    handle, path = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(handle, "w", encoding="utf-8") as f:
        f.write(text)
    return path


# ----- the assignment's rules ----------------------------------------------

def find_banned_code(program):
    """Return the banned imports and calls in program: library sorting, heaps, user prompts."""
    with open(os.path.join(HERE, program), encoding="utf-8") as f:
        tree = ast.parse(f.read())
    found = []
    for node in ast.walk(tree):
        modules = []
        if isinstance(node, ast.Import):
            modules = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            modules = [node.module or ""]
        found += [f"import {module} (line {node.lineno})"
                  for module in modules if module.split(".")[0] in BANNED_MODULES]
        if isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id in ("sorted", "input"):
                found.append(f"{func.id}() (line {node.lineno})")
            elif isinstance(func, ast.Attribute) and func.attr == "sort":
                found.append(f".sort() (line {node.lineno})")
    return found


# ----- Problems 1 and 2: sorting --------------------------------------------

def random_lists(rng, non_negative):
    """Yield test lists: edge cases first, then random lists of many sizes and value ranges."""
    low = 0 if non_negative else -50
    yield from ([], [5], [3, 3], [2, 1], [7] * 30, list(range(40)), list(range(40, 0, -1)))
    for _ in range(1500):
        size = rng.choice([rng.randint(0, 10), rng.randint(0, 100)])
        spread = rng.choice([3, 50, 100000])     # 3: many repeats; 100000: few repeats
        yield [rng.randint(low, spread) for _ in range(size)]


def check_sorter(function, non_negative):
    """Sort 1,500+ random and edge-case lists; return an error message or None."""
    rng = random.Random(7)
    for values in random_lists(rng, non_negative):
        result = function(list(values))
        if not sorted_correctly(values, result):
            return f"wrong result for {values}"
    return None


def check_quick_sort_depth():
    """Sorted, reversed and all-equal input are where a simple quick sort recurses n levels deep.

    Python stops at about 1,000 levels, so 20,000 values would crash a quick
    sort without the median-of-three pivot and the shorter-part-first recursion.
    """
    big = list(range(20000))
    return all(sorted_correctly(values, quick_sort.quick_sort(list(values)))
               for values in (big, big[::-1], [4] * 20000))


class Item:
    """A value with a tag. Items compare by value only; the tags show if equal values moved."""

    def __init__(self, value, tag):
        self.value, self.tag = value, tag

    def __lt__(self, other):
        return self.value < other.value

    def __le__(self, other):
        return self.value <= other.value

    def __gt__(self, other):
        return self.value > other.value


def check_stable(function):
    """True if equal values keep their original order (their tags stay increasing)."""
    rng = random.Random(3)
    for _ in range(300):
        items = [Item(rng.randint(0, 5), tag) for tag in range(rng.randint(0, 40))]
        result = function(list(items))
        for k in range(len(result) - 1):
            if result[k].value == result[k + 1].value and result[k].tag > result[k + 1].tag:
                return False
    return True


def check_digit_pass_stable():
    """True if each radix pass keeps values with the same digit in their original order."""
    rng = random.Random(5)
    for _ in range(300):
        values = [rng.randint(0, 9999) for _ in range(rng.randint(0, 60))]
        for place in (1, 10, 100, 1000):
            result = radix_sort.counting_sort_by_digit(values, place)
            for digit in range(10):
                same = [v for v in values if (v // place) % 10 == digit]
                if [v for v in result if (v // place) % 10 == digit] != same:
                    return False
            if not is_non_decreasing([(v // place) % 10 for v in result]):
                return False
    return True


def parse_sort_output(output):
    """Return (input values, sorted values) printed by a sorting program, or None."""
    if "Input values" not in output or "Sorted values:" not in output:
        return None
    before, after = output.split("Sorted values:")
    printed_input = before.split("Input values (in file order):")[1]
    numbers = lambda text: [int(token) for token in re.findall(r"-?\d+", text)]  # noqa: E731
    return numbers(printed_input), numbers(after)


def read_values(path):
    with open(path, encoding="utf-8") as f:
        return [int(line) for line in f.read().split()]


# ----- Problem 3: stable matching ----------------------------------------------

def blocking_pair(men_prefs, women_rank, partner):
    """Return a (man, woman) who prefer each other to their partners; None if it is stable."""
    wife = {m: w for w, m in enumerate(partner)}
    for m, prefs in enumerate(men_prefs):
        for w in prefs:
            if w == wife[m]:
                break                    # every woman after his wife is worse for him
            if women_rank[w][m] < women_rank[w][partner[w]]:
                return m, w
    return None


def check_man_optimal(runs=400):
    """Compare Gale-Shapley with every possible matching for small random inputs.

    The result must be stable, and every man must get the best partner he has
    in any stable matching. Returns an error message or None.
    """
    rng = random.Random(11)
    for _ in range(runs):
        n = rng.randint(1, 6)
        men_prefs = [rng.sample(range(n), n) for _ in range(n)]
        women_rank = []
        for _ in range(n):
            order = rng.sample(range(n), n)
            rank = [0] * n
            for position, m in enumerate(order):
                rank[m] = position
            women_rank.append(rank)
        partner = stable_matching.stable_matching(men_prefs, women_rank)
        if blocking_pair(men_prefs, women_rank, partner) is not None:
            return f"unstable result for n = {n}"
        stable = [list(p) for p in itertools.permutations(range(n))
                  if blocking_pair(men_prefs, women_rank, list(p)) is None]
        for m in range(n):
            gs_wife = partner.index(m)
            best = min(men_prefs[m].index(p.index(m)) for p in stable)
            if men_prefs[m].index(gs_wife) != best:
                return f"man {m} did not get his best stable partner (n = {n})"
    return None


def read_answer(answer):
    """Return the expected couples. "file#title" reads one section of Marriage_answers.txt."""
    path, _, section = answer.partition("#")
    with open(os.path.join(HERE, "marriage", path), encoding="utf-8") as f:
        lines = [line.strip() for line in f.read().splitlines()]
    if section:                          # title line, blank line(s), couples, blank line
        start = lines.index(section) + 1
        while start < len(lines) and not lines[start]:
            start += 1
        end = lines.index("", start) if "" in lines[start:] else len(lines)
        lines = lines[start:end]
    return [line for line in lines if line]


def check_matching_output(input_name, output):
    """Return (couples printed, problem or None): the couples must form a stable matching."""
    lines = output.splitlines()
    header = [k for k, line in enumerate(lines) if line.startswith("Stable matching")]
    if not header:
        return [], "no matching printed"
    couples = lines[header[0] + 1:]
    with open(os.path.join(HERE, "marriage", input_name), encoding="utf-8") as f:
        men, women, men_prefs, women_rank = stable_matching.parse_input(f.read())
    man_number = {name: m for m, name in enumerate(men)}
    if [line.split()[1] for line in couples] != women:
        return couples, "couples are not in the order the women appear"
    partner = [man_number[line.split()[0]] for line in couples]
    if blocking_pair(men_prefs, women_rank, partner) is not None:
        return couples, "the printed matching is not stable"
    if not output.startswith(f"Input (marriage/{input_name}):"):
        return couples, "the input is not printed first"
    return couples, None


# ----- main ---------------------------------------------------------------

def main():
    passed = failed = 0

    def report(ok, text):
        nonlocal passed, failed
        print(f"{'PASS' if ok else 'FAIL':5} {text}")
        if ok:
            passed += 1
        else:
            failed += 1

    print("Rules")
    for program in PROGRAMS:
        banned = find_banned_code(program)
        report(not banned, f"{program}: no sort(), sorted(), heapq or input()"
               + (f" -- found {', '.join(banned)}" if banned else ""))

    print("\nProblems 1 and 2: random tests")
    for program, (function, _, non_negative) in SORTERS.items():
        problem = check_sorter(function, non_negative)
        report(problem is None, f"{program}: 1,500 random lists and edge cases sorted correctly"
               + (f" -- {problem}" if problem else ""))
    report(check_quick_sort_depth(), "quick_sort.py: 20,000 sorted, reversed and equal values "
           "without reaching Python's recursion limit")
    report(check_stable(merge_sort.merge_sort),
           "merge_sort.py: stable (equal values keep their order)")
    report(check_stable(insertion_sort.insertion_sort), "insertion_sort.py: stable")
    report(check_digit_pass_stable(), "radix_sort.py: every digit pass is stable")

    print("\nProblems 1 and 2: input files")
    for program, (_, folder, _) in SORTERS.items():
        for name in ("small.txt", "medium.txt", "large.txt"):
            values = read_values(os.path.join(HERE, folder, name))
            code, output = run([program, f"{folder}/{name}"])
            saved = save_output(folder, name, program, output)
            parsed = parse_sort_output(output)
            ok = (code == 0 and parsed is not None and parsed[0] == values
                  and sorted_correctly(values, parsed[1]))
            report(ok, f"{program} {folder}/{name}: {len(values)} values printed in file order, "
                   f"then sorted  ->  {saved}")

    print("\nProblems 1 and 2: invalid input gets an error message, not a traceback")
    bad_files = [("a line that is not an integer", "4\nseven\n", "sorting"),
                 ("a negative value for radix sort", "4\n-7\n", "radix")]
    for description, text, folder in bad_files:
        path = write_temp(text)
        try:
            for program, (_, program_folder, _) in SORTERS.items():
                if folder == "radix" and program_folder != "radix":
                    continue
                code, output = run([program, path])
                ok = code == 1 and output.startswith("Error:") and "Traceback" not in output
                message = output.strip().replace(path, "<file>")
                report(ok, f"{program}: {description}  ->  {message}")
        finally:
            os.remove(path)
    code, output = run(["merge_sort.py", "no_such_file.txt"])
    report(code == 1 and "cannot read" in output and "Traceback" not in output,
           f"merge_sort.py: a missing file  ->  {output.strip()}")

    print("\nProblem 3: Gale-Shapley")
    problem = check_man_optimal()
    report(problem is None, "400 random inputs (n = 1-6): stable, and every man gets his best "
           "stable partner (checked against every possible matching)"
           + (f" -- {problem}" if problem else ""))
    for input_name, answer in MARRIAGE_CASES:
        code, output = run(["stable_matching.py", f"marriage/{input_name}"])
        saved = save_output("marriage", input_name, "stable_matching.py", output)
        couples, problem = check_matching_output(input_name, output) if code == 0 else ([], output)
        expected = read_answer(answer)
        ok = code == 0 and problem is None and couples == expected
        report(ok, f"marriage/{input_name}: {len(couples)} couples, stable, same as "
               f"{answer.replace('#', ' section ')}  ->  {saved}"
               + (f" -- {problem}" if problem else ""))

    code, output = run(["stable_matching.py", "marriage/badInput.txt"])
    save_output("marriage", "badInput.txt", "stable_matching.py", output)
    report(code == 1 and output.startswith("Error") and "Traceback" not in output,
           f"marriage/badInput.txt: {output.strip()}")
    for description, text, expected in INVALID_MARRIAGE:
        path = write_temp(text)
        try:
            code, output = run(["stable_matching.py", path])
        finally:
            os.remove(path)
        ok = (code == 1 and output.startswith("Error") and expected in output
              and "Traceback" not in output)
        message = output.strip().split(": ", 1)[-1]
        report(ok, f"invalid input, {description}: {message}")

    print(f"\n{passed} passed, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
