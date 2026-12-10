"""Test all three problems: the assignment's rules, random tests, and every supplied input file.

Usage: python run_tests.py

Each program is run on every supplied input file in two ways, with the file
name as an argument and with the file redirected to standard input, the same
as from a terminal. The output is saved as <folder>/output/<input>_<program>.txt
(overwritten on every run) and compared with the answer key at the end of
final.txt. Random tests compare each algorithm with a slow but obviously
correct method: trying every path, every order of fixing the cracks, or
every set of trails.
"""
import ast
import itertools
import os
import random
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True   # do not leave a __pycache__ folder behind
import flood    # noqa: E402  (needs HERE on the import path first)
import kruskal  # noqa: E402
import ski      # noqa: E402

PROGRAMS = {   # program -> folder of its supplied input files
    "ski.py": "ski-inputs",
    "flood.py": "flood_inputs",
    "kruskal.py": "park_resources",
}
ALLOWED_IMPORTS = {   # anything else (networkx, scipy, ...) is a FAIL
    "shared_io.py": {"sys"},
    "ski.py": {"sys", "itertools", "shared_io"},
    "flood.py": {"sys", "heapq", "shared_io"},
    "kruskal.py": {"sys", "shared_io"},
}

# Invalid inputs: (program, description, file text, words the error message must contain).
INVALID = [
    ("ski.py", "empty file", "", "first two lines"),
    ("ski.py", "m is a word", "four\n5\n", "must be an integer"),
    ("ski.py", "m is 0", "0\n5\n", "at least 1"),
    ("ski.py", "too few altitudes", "2\n2\n1 2\n3\n", "needs 4 altitudes, but the file has 3"),
    ("ski.py", "an altitude is not a number", "2\n2\n1 2\n3 x\n", "row 2, column 2"),
    ("flood.py", "empty file", "", "first three lines"),
    ("flood.py", "the threshold is 0", "1\n0\n3\n0 7\n", "positive"),
    ("flood.py", "a crack line is missing", "2\n10\n3\n0 7\n", "but there are 2 numbers"),
    ("flood.py", "the times go down", "2\n10\n3\n4 7\n1 8\n", "non-decreasing order"),
    ("flood.py", "a size is not a number", "1\n10\n3\n0 big\n", "the size of crack 1"),
    ("kruskal.py", "empty file", "", "empty"),
    ("kruskal.py", "a site is listed twice", "Gate Lake Gate\n", "more than once"),
    ("kruskal.py", "a trail names an unknown site", "Gate Lake\nGate Pond 4\n", "Pond is not one"),
    ("kruskal.py", "a trail has no cost", "Gate Lake\nGate Lake\n", "two site names and a cost"),
    ("kruskal.py", "a cost is not a number", "Gate Lake\nGate Lake cheap\n", "the cost must be"),
]


# ----- helpers --------------------------------------------------------------

def run(args, stdin_path=None):
    """Run a Python program from this folder; return (exit code, stdout, stderr).

    check=False: a crash must not stop the test run; it is reported as a FAIL.
    PYTHONDONTWRITEBYTECODE stops the programs leaving a __pycache__ folder.
    """
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    stdin = open(stdin_path, "rb") if stdin_path else subprocess.DEVNULL
    try:
        result = subprocess.run([sys.executable] + args, stdin=stdin, check=False,
                                capture_output=True, text=True, cwd=HERE, env=env)
    finally:
        if stdin_path:
            stdin.close()
    return result.returncode, result.stdout, result.stderr


def save_output(folder, input_name, program, output):
    name = f"{os.path.splitext(input_name)[0]}_{os.path.splitext(program)[0]}.txt"
    with open(os.path.join(HERE, folder, "output", name), "w", encoding="utf-8", newline="\n") as f:
        f.write(output)
    return f"{folder}/output/{name}"


def read_answer_key():
    """Return {(program, input file name): expected output} from the end of final.txt."""
    with open(os.path.join(HERE, "final.txt"), encoding="utf-8-sig") as f:
        key = f.read().split("Answer Key", 1)[1]
    runs = re.findall(r"^\$ python3 (\S+) < (\S+)\n(.*?)(?=^\$ |^Problem \d|\Z)", key, re.M | re.S)
    return {(program, os.path.basename(path)): output.strip() + "\n"
            for program, path, output in runs}


def input_files(folder):
    """The input files in folder, in numeric order (ski_input2 before ski_input10)."""
    names = [name for name in os.listdir(os.path.join(HERE, folder)) if name.endswith(".txt")]
    return sorted(names, key=lambda name: [int(part) if part.isdigit() else part
                                           for part in re.split(r"(\d+)", name)])


def write_temp(text):
    handle, path = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(handle, "w", encoding="utf-8") as f:
        f.write(text)
    return path


# ----- the assignment's rules ----------------------------------------------

def check_code(program):
    """Return the rule breaks in program: input() calls and imports outside its allowed list."""
    with open(os.path.join(HERE, program), encoding="utf-8") as f:
        tree = ast.parse(f.read())
    found = []
    for node in ast.walk(tree):
        modules = []
        if isinstance(node, ast.Import):
            modules = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            modules = [node.module or ""]
        found += [f"import {module} (line {node.lineno})" for module in modules
                  if module.split(".")[0] not in ALLOWED_IMPORTS[program]]
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "input":
            found.append(f"input() (line {node.lineno})")
    return found


# ----- Problem 1: the longest ski run ---------------------------------------

NEIGHBOURS = [(di, dj) for di in (-1, 0, 1) for dj in (-1, 0, 1) if (di, dj) != (0, 0)]


def brute_force_run(m, n, grid):
    """The longest run found by following every downhill path from every cell (no memory)."""
    def longest_from(i, j):
        steps = 0
        for di, dj in NEIGHBOURS:
            a, b = i + di, j + dj
            if 0 <= a < m and 0 <= b < n and grid[a * n + b] < grid[i * n + j]:
                steps = max(steps, 1 + longest_from(a, b))
        return steps
    return max(longest_from(i, j) for i in range(m) for j in range(n))


def check_ski(runs=2000):
    """Compare ski.longest_run with brute_force_run on small random mountains."""
    rng = random.Random(1)
    for _ in range(runs):
        m, n = rng.randint(1, 5), rng.randint(1, 5)
        grid = [rng.randint(0, rng.choice([2, 9, 1000])) for _ in range(m * n)]
        if ski.longest_run(m, n, grid) != brute_force_run(m, n, grid):
            return f"wrong length for the {m} x {n} mountain {grid}"
    return None


def check_run_is_real(path, m, n, grid, length):
    """True if path is a run of the given length: neighbours, each strictly lower."""
    if len(path) != length + 1:
        return False
    for (i, j), (a, b) in zip(path, path[1:]):
        if max(abs(a - i), abs(b - j)) != 1 or not grid[a * n + b] < grid[i * n + j]:
            return False
    return all(0 <= i < m and 0 <= j < n for i, j in path)


# ----- Problem 2: the flood ----------------------------------------------------

def step_by_step(threshold, drain, cracks):
    """The rules followed literally: every time unit is simulated and every crack grown by 1.

    cracks: (time, size) in non-decreasing time. Slow, but obviously the rules.
    """
    unfixed, water, highest, k, t = [], 0, 0, 0, 0
    while k < len(cracks) or unfixed:
        while k < len(cracks) and cracks[k][0] == t:
            unfixed.append(cracks[k][1])
            k += 1
        if unfixed:
            unfixed.remove(max(unfixed))
        water = max(0, water + sum(unfixed) - drain)
        highest = max(highest, water)
        if water >= threshold:
            return ("FLOOD", t, water)
        unfixed = [size + 1 for size in unfixed]
        t += 1
    return ("SAFE", highest)


def every_order(threshold, drain, cracks):
    """The outcomes of every possible choice of crack to fix in every time unit.

    Returns (the latest time any choice floods, or None if none floods; the
    lowest highest-water of the choices that stay safe, or None if none does).
    """
    floods, safes = [], []

    def explore(unfixed, water, highest, k, t):
        while k < len(cracks) and cracks[k][0] == t:
            unfixed = unfixed + [cracks[k][1]]
            k += 1
        if not unfixed and k == len(cracks):
            safes.append(highest)
            return
        choices = range(len(unfixed)) if unfixed else [None]
        for choice in choices:
            rest = [size for c, size in enumerate(unfixed) if c != choice]
            new_water = max(0, water + sum(rest) - drain)
            if new_water >= threshold:
                floods.append(t)
            else:
                explore([size + 1 for size in rest], new_water, max(highest, new_water), k, t + 1)

    explore([], 0, 0, 0, 0)
    return (max(floods) if floods else None), (min(safes) if safes else None)


def random_dam(rng, n_max):
    n = rng.randint(0, n_max)
    times = [rng.randint(0, 6) for _ in range(n)]
    times.sort()
    cracks = [(time, rng.randint(1, 9)) for time in times]
    return rng.randint(1, 60), rng.randint(1, 8), cracks


def check_flood_rules(runs=3000):
    """Compare largest_first (keys, running sum, skipped idle time) with step_by_step."""
    rng = random.Random(2)
    for _ in range(runs):
        threshold, drain, cracks = random_dam(rng, 8)
        cracks = [(time * rng.choice([1, 1, 50]), size) for time, size in cracks]  # some long gaps
        cracks.sort()
        got = flood.largest_first(threshold, drain, [c[0] for c in cracks], [c[1] for c in cracks])
        if got != step_by_step(threshold, drain, cracks):
            return f"different result for threshold {threshold}, drain {drain}, cracks {cracks}"
    return None


def check_flood_best(runs=1500):
    """Largest-first must be at least as good as every other order of fixing the cracks."""
    rng = random.Random(3)
    for _ in range(runs):
        threshold, drain, cracks = random_dam(rng, 5)
        got = flood.largest_first(threshold, drain, [c[0] for c in cracks], [c[1] for c in cracks])
        latest_flood, best_safe = every_order(threshold, drain, cracks)
        if got[0] == "SAFE" and got[1] != best_safe:
            return f"SAFE with water {got[1]}, but another order reaches only {best_safe}: {cracks}"
        if got[0] == "FLOOD" and (best_safe is not None or latest_flood != got[1]):
            return f"FLOOD at {got[1]}, but another order does better: {cracks}"
    return None


# ----- Problem 3: Kruskal ------------------------------------------------------

def spanning_trees(site_count, trails):
    """Every set of site_count - 1 trails that connects all the sites (tiny parks only)."""
    for chosen in itertools.combinations(range(len(trails)), site_count - 1):
        label = list(range(site_count))
        for k in chosen:
            a, b = label[trails[k][0]], label[trails[k][1]]
            label = [a if x == b else x for x in label]
        if len(set(label)) == 1:
            yield chosen


def check_kruskal(runs=2000):
    """Compare kruskal.kruskal with the cheapest of every spanning tree, on tiny random parks
    that include repeated pairs, trails from a site to itself and unconnectable sites."""
    rng = random.Random(4)
    for _ in range(runs):
        sites = rng.randint(1, 5)
        trails = [(rng.randrange(sites), rng.randrange(sites), rng.randint(1, 6), "")
                  for _ in range(rng.randint(0, 7))]
        paved = kruskal.kruskal(sites, trails)
        trees = list(spanning_trees(sites, trails))
        if (paved is None) != (not trees):
            return f"connectable = {paved is not None}, but should be {bool(trees)}: {trails}"
        if paved is None:
            continue
        cheapest = min(sum(trails[k][2] for k in tree) for tree in trees)
        costs = [trails[k][2] for k in paved]
        if sum(costs) != cheapest or tuple(sorted(paved)) not in trees or costs != sorted(costs):
            return f"not the cheapest spanning tree in Kruskal order: {trails}"
        for k, later in zip(paved, paved[1:]):
            if trails[k][2] == trails[later][2] and later < k:
                return f"equal costs not taken in input order: {trails}"
    return None


class StopWatchingUnionFind(kruskal.UnionFind):
    """The program's UnionFind, raising an error if a trail is tried after every site is connected."""

    def union(self, a, b):
        if self.sets == 1:
            raise AssertionError("a trail was tried after every site was connected")
        return super().union(a, b)


def check_stops_early():
    """Kruskal must stop as soon as every site is connected: the supplied parks and random ones."""
    rng = random.Random(6)
    parks = []
    for name in input_files("park_resources"):
        with open(os.path.join(HERE, "park_resources", name), encoding="utf-8") as f:
            sites, trails = kruskal.parse(f.read())
        parks.append((len(sites), trails))
    for _ in range(500):
        sites = rng.randint(1, 8)
        parks.append((sites, [(rng.randrange(sites), rng.randrange(sites), rng.randint(1, 9), "")
                              for _ in range(rng.randint(0, 20))]))
    kruskal.UnionFind = StopWatchingUnionFind
    try:
        for sites, trails in parks:
            kruskal.kruskal(sites, trails)
    except AssertionError as error:
        return str(error)
    finally:
        kruskal.UnionFind = StopWatchingUnionFind.__bases__[0]
    return None


def check_union_find(runs=5000):
    """union() must return False exactly when the two are already connected."""
    rng = random.Random(5)
    sets, label = kruskal.UnionFind(30), list(range(30))
    for _ in range(runs):
        a, b = rng.randrange(30), rng.randrange(30)
        joined = sets.union(a, b)
        if joined != (label[a] != label[b]):
            return f"union({a}, {b}) returned {joined}"
        old, new = label[b], label[a]
        label = [new if x == old else x for x in label]
        if sets.sets != len(set(label)):
            return f"{sets.sets} sets, but there are {len(set(label))}"
    return None


# ----- main -------------------------------------------------------------------

def main():
    passed = failed = 0

    def report(ok, text):
        nonlocal passed, failed
        print(f"{'PASS' if ok else 'FAIL':5} {text}")
        if ok:
            passed += 1
        else:
            failed += 1

    def report_check(check, text):
        try:
            problem = check()
        except Exception as crash:   # a crash in a program under test is a FAIL, not the end
            problem = f"CRASHED: {type(crash).__name__}: {crash}"
        report(problem is None, text + (f" -- {problem}" if problem else ""))

    answers = read_answer_key()

    print("Rules")
    for program, allowed in ALLOWED_IMPORTS.items():
        found = check_code(program)
        report(not found, f"{program}: no input(); imports only {', '.join(sorted(allowed))}"
               + (f" -- found {', '.join(found)}" if found else ""))

    sections = {
        "ski.py": ("Problem 1: the longest ski run", [
            (check_ski, "ski.py: 2,000 random mountains (up to 5 x 5, many equal altitudes) "
                        "match following every downhill path")]),
        "flood.py": ("Problem 2: the flood", [
            (check_flood_rules, "flood.py: 3,000 random dams give the same result as simulating "
                                "every time unit and growing every crack, as the rules say"),
            (check_flood_best, "flood.py: 1,500 small dams: no order of fixing the cracks floods "
                               "later or keeps the water lower than largest-first")]),
        "kruskal.py": ("Problem 3: Kruskal's algorithm", [
            (check_kruskal, "kruskal.py: 2,000 random parks (repeated pairs, self-trails, "
                            "unconnectable sites) match the cheapest of every spanning tree"),
            (check_union_find, "kruskal.py: union-find agrees with simple labels over 5,000 "
                               "random unions"),
            (check_stops_early, "kruskal.py: stops as soon as every site is connected (the "
                                "supplied parks and 500 random ones)")]),
    }

    for program, folder in PROGRAMS.items():
        title, checks = sections[program]
        print(f"\n{title}")
        for check, text in checks:
            report_check(check, text)
        for name in input_files(folder):
            path = f"{folder}/{name}"
            code, output, error = run([program, path])
            saved = save_output(folder, name, program, output + error)
            code_in, output_in, _ = run([program], stdin_path=os.path.join(HERE, path))
            expected = answers.get((program, name))
            summary = " ".join(output.split()[-1:] if program == "ski.py"
                               else output.split()[:3] if program == "flood.py"
                               else output.splitlines()[-1:])
            ok = code == 0 and code_in == 0 and output == expected and output_in == output
            note = ("" if output_in == output else " -- standard input gave a different output")
            report(ok, f"{program} {path}: {summary}, same as the answer key  ->  {saved}"
                   + ("" if expected else " -- NOT IN THE ANSWER KEY") + note)
            if program == "ski.py" and ok:
                with open(os.path.join(HERE, path), "rb") as f:
                    m, n, grid = ski.parse(f.read())
                run_cells = ski.one_longest_run(m, n, grid)
                report(check_run_is_real(run_cells, m, n, grid, int(output)),
                       f"ski.py {path} --show: the {len(run_cells)}-cell run it prints is real "
                       f"(each cell a lower neighbour of the one before)")

    print("\nInvalid input gets an error message, not a traceback")
    for program, description, text, expected in INVALID:
        path = write_temp(text)
        try:
            code, output, error = run([program, path])
        finally:
            os.remove(path)
        ok = code == 1 and error.startswith("Error:") and expected in error and "Traceback" not in error
        report(ok, f"{program}: {description}  ->  {error.strip().replace(path, '<file>')}")
    for program in PROGRAMS:
        code, output, error = run([program, "no_such_file.txt"])
        report(code == 1 and "cannot read" in error and "Traceback" not in error,
               f"{program}: a missing file  ->  {error.strip()}")

    print(f"\n{passed} passed, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
