# CS526 Homework 7
### Jia Chen
## Introduction

This homework has three problems, all written in Python 3. As the assignment requires, no library sorting or priority-queue code is used: there is no `sort()`, `sorted()` or `heapq`. Every algorithm is written by hand, and `run_tests.py` checks this rule automatically.

| Problem | Program | What it does |
|---|---|---|
| 1. Merge, quick and insertion sort | `merge_sort.py`, `quick_sort.py`, `insertion_sort.py` | Each sorts a file of integers (negatives and repeats allowed) and prints the values in file order, then sorted. Reading and printing are shared in `sort_io.py`. |
| 2. Radix sort | `radix_sort.py` | Least-significant-digit radix sort in base 10, using a stable counting sort for each digit. |
| 3. Stable matching | `stable_matching.py` | Gale–Shapley with the men proposing. Prints the input and then the couples, or a clear error message for an invalid file. |

For each problem, this README explains the steps followed to solve it and **why each piece of code is written the way it is**. `readme.txt` is the plain-text readme the assignment asks for. It has the same commands and a summary of these explanations.

**Contents:** [How to run](#how-to-run) · [Running all the tests](#running-all-the-tests) · [Screenshots](#screenshots) · [How each problem was approached](#how-each-problem-was-approached) · [Problem 1](#problem-1-merge-sort-quick-sort-and-insertion-sort) · [Problem 2](#problem-2-radix-sort) · [Problem 3](#problem-3-stable-matching-with-gale-shapley) · [Interesting aspects](#interesting-aspects)

### Folder layout

```
Homework7/
|-- sort_io.py             reading and printing shared by the four sorting programs
|-- merge_sort.py          Problem 1
|-- quick_sort.py          Problem 1
|-- insertion_sort.py      Problem 1
|-- radix_sort.py          Problem 2
|-- stable_matching.py     Problem 3
|-- run_tests.py           tests all three problems
|-- readme.txt             plain-text readme required by the assignment
|-- README.md              this file
|-- homework7.txt          the assignment
|-- .gitignore             keeps Python's __pycache__ folder out of git
|-- screenshots/           the 16 screenshots of the programs running
|-- sorting/               Problem 1 inputs: small.txt (15), medium.txt (50), large.txt (500)
|   `-- output/              the 9 outputs, written by run_tests.py
|-- radix/                 Problem 2 inputs: small.txt (15), medium.txt (50), large.txt (500)
|   `-- output/
`-- marriage/              Problem 3: the supplied input and answer files, plus assignment_example.txt
    `-- output/
```

## How to run

### Requirements

- **Python 3.6 or newer.** Check with `python --version`.
- **Nothing to install.** Only the Python standard library is used.

### Step 1: Open a terminal in the `Homework7` folder

```
cd path/to/CS526/Homework7
```

### Step 2: Run a program with its input file

Every program takes exactly one input file name. The commands below work the same in Windows PowerShell, Command Prompt, Git Bash, macOS and Linux. On macOS and Linux, type `python3` if `python` is not found.

**Problem 1** (nine runs: three programs × three files):

```
python merge_sort.py sorting/small.txt
python merge_sort.py sorting/medium.txt
python merge_sort.py sorting/large.txt
python quick_sort.py sorting/small.txt
python quick_sort.py sorting/medium.txt
python quick_sort.py sorting/large.txt
python insertion_sort.py sorting/small.txt
python insertion_sort.py sorting/medium.txt
python insertion_sort.py sorting/large.txt
```

**Problem 2:**

```
python radix_sort.py radix/small.txt
python radix_sort.py radix/medium.txt
python radix_sort.py radix/large.txt
```

**Problem 3:**

```
python stable_matching.py marriage/marraige_ten.txt
python stable_matching.py marriage/badInput.txt
python stable_matching.py marriage/marriage_hundred.txt > marriage/output/marriage_hundred_stable_matching.txt
python stable_matching.py marriage/marraige_thousand.txt > marriage/output/marraige_thousand_stable_matching.txt
```

The output for the hundred and thousand files includes the whole input, which is 13.6 MB for the thousand file. So it is written to a file, as the assignment allows. To see the start and end of an output file:

| Shell | Command |
|---|---|
| PowerShell | `Get-Content marriage/output/marraige_thousand_stable_matching.txt -TotalCount 5` and `... -Tail 5` |
| Git Bash, macOS, Linux | `head -5 marriage/output/marraige_thousand_stable_matching.txt` and `tail -5 ...` |

The supplied file names keep the assignment's spelling, `marraige`.

### Example output

`python merge_sort.py sorting/small.txt` (quick sort and insertion sort print the same, with their own name in the first line):

```
Merge sort: sorting/small.txt (15 values)

Input values (in file order):
 12  -5   7   0  33  -5  18   7 -21   4  99   0  -1   7  15

Sorted values:
-21  -5  -5  -1   0   0   4   7   7   7  12  15  18  33  99
```

`python radix_sort.py radix/small.txt`:

```
Radix sort (LSD, base 10): radix/small.txt (15 values)

Input values (in file order):
   7   42 9001    0  315   42    8 1200   56    7  999   10    3   42  670

Sorted values:
   0    3    7    7    8   10   42   42   42   56  315  670  999 1200 9001
```

`python stable_matching.py marriage/marraige_ten.txt` (end of the output):

```
Stable matching (men proposing), one couple per line in the order the women appear:
Robert Roberta
Benjamin Christine
David Cynthia
Kenneth Julia
James Stella
Shane Karen
John Marjorie
Eddie Florence
Barry Deborah
Travis Katie
```

`python stable_matching.py marriage/badInput.txt`:

```
Error in marriage/badInput.txt: n = 10, so there must be 20 person lines (10 men, then 10 women), but there are 23
```

## Running all the tests

```
python run_tests.py
```

It takes about 7 seconds and checks five things:

1. **The rules.** It reads each program's code with Python's `ast` module and looks for `sort()`, `sorted()`, `heapq`, `bisect`, `queue` and `input()`. Finding any of them is a `FAIL`.
2. **Random tests for Problems 1 and 2.** Each sort function gets more than 1,500 random and edge-case lists: empty, one value, all equal, already sorted, reversed, many repeats. A result passes if it never decreases and holds exactly the same values as the input. That is checked by counting values, so the tester uses no library sorting either. It also checks that merge sort, insertion sort and every radix digit pass are **stable**, and that quick sort handles 20,000 sorted, reversed and equal values.
3. **The input files.** It runs every program on every input file, exactly as the commands above do, and saves the output in the folder's `output/` subfolder. It checks that the input values are printed in file order and the sorted values are correct.
4. **Stable matching.** On 400 small random inputs (n = 1–6), it compares the result with *every possible matching*. The result must be stable, and every man must get the best partner he has in any stable matching. The supplied files must give exactly the couples in the answer files.
5. **Invalid input.** `badInput.txt` and eleven more invalid files must each produce an error message saying what is wrong, never a Python traceback. The eleven cover a bad n, the wrong number of lines, a repeated person, and short or wrong preference lists.

Expected output:

```
Rules
PASS  sort_io.py: no sort(), sorted(), heapq or input()
PASS  merge_sort.py: no sort(), sorted(), heapq or input()
PASS  quick_sort.py: no sort(), sorted(), heapq or input()
PASS  insertion_sort.py: no sort(), sorted(), heapq or input()
PASS  radix_sort.py: no sort(), sorted(), heapq or input()
PASS  stable_matching.py: no sort(), sorted(), heapq or input()

Problems 1 and 2: random tests
PASS  merge_sort.py: 1,500 random lists and edge cases sorted correctly
PASS  quick_sort.py: 1,500 random lists and edge cases sorted correctly
PASS  insertion_sort.py: 1,500 random lists and edge cases sorted correctly
PASS  radix_sort.py: 1,500 random lists and edge cases sorted correctly
PASS  quick_sort.py: 20,000 sorted, reversed and equal values without reaching Python's recursion limit
PASS  merge_sort.py: stable (equal values keep their order)
PASS  insertion_sort.py: stable
PASS  radix_sort.py: every digit pass is stable

Problems 1 and 2: input files
PASS  merge_sort.py sorting/small.txt: 15 values printed in file order, then sorted  ->  sorting/output/small_merge_sort.txt
PASS  merge_sort.py sorting/medium.txt: 50 values printed in file order, then sorted  ->  sorting/output/medium_merge_sort.txt
PASS  merge_sort.py sorting/large.txt: 500 values printed in file order, then sorted  ->  sorting/output/large_merge_sort.txt
PASS  quick_sort.py sorting/small.txt: 15 values printed in file order, then sorted  ->  sorting/output/small_quick_sort.txt
PASS  quick_sort.py sorting/medium.txt: 50 values printed in file order, then sorted  ->  sorting/output/medium_quick_sort.txt
PASS  quick_sort.py sorting/large.txt: 500 values printed in file order, then sorted  ->  sorting/output/large_quick_sort.txt
PASS  insertion_sort.py sorting/small.txt: 15 values printed in file order, then sorted  ->  sorting/output/small_insertion_sort.txt
PASS  insertion_sort.py sorting/medium.txt: 50 values printed in file order, then sorted  ->  sorting/output/medium_insertion_sort.txt
PASS  insertion_sort.py sorting/large.txt: 500 values printed in file order, then sorted  ->  sorting/output/large_insertion_sort.txt
PASS  radix_sort.py radix/small.txt: 15 values printed in file order, then sorted  ->  radix/output/small_radix_sort.txt
PASS  radix_sort.py radix/medium.txt: 50 values printed in file order, then sorted  ->  radix/output/medium_radix_sort.txt
PASS  radix_sort.py radix/large.txt: 500 values printed in file order, then sorted  ->  radix/output/large_radix_sort.txt

Problems 1 and 2: invalid input gets an error message, not a traceback
PASS  merge_sort.py: a line that is not an integer  ->  Error: line 2 of <file> is not an integer: 'seven'
PASS  quick_sort.py: a line that is not an integer  ->  Error: line 2 of <file> is not an integer: 'seven'
PASS  insertion_sort.py: a line that is not an integer  ->  Error: line 2 of <file> is not an integer: 'seven'
PASS  radix_sort.py: a line that is not an integer  ->  Error: line 2 of <file> is not an integer: 'seven'
PASS  radix_sort.py: a negative value for radix sort  ->  Error: line 2 of <file> is -7, but radix sort needs values of 0 or more
PASS  merge_sort.py: a missing file  ->  Error: cannot read no_such_file.txt: No such file or directory

Problem 3: Gale-Shapley
PASS  400 random inputs (n = 1-6): stable, and every man gets his best stable partner (checked against every possible matching)
PASS  marriage/assignment_example.txt: 2 couples, stable, same as assignment_example_ans.txt  ->  marriage/output/assignment_example_stable_matching.txt
PASS  marriage/marraige_ten.txt: 10 couples, stable, same as Marriage_answers.txt section ten.txt  ->  marriage/output/marraige_ten_stable_matching.txt
PASS  marriage/marriage_hundred.txt: 100 couples, stable, same as hundred_ans.txt  ->  marriage/output/marriage_hundred_stable_matching.txt
PASS  marriage/marraige_thousand.txt: 1000 couples, stable, same as marriage_thousand_ans.txt  ->  marriage/output/marraige_thousand_stable_matching.txt
PASS  marriage/badInput.txt: Error in marriage/badInput.txt: n = 10, so there must be 20 person lines (10 men, then 10 women), but there are 23
PASS  invalid input, empty file: the file is empty; the first line must be a positive integer n
PASS  invalid input, n is a word: line 1: the first line must be a positive integer n, but it is 'two'
PASS  invalid input, n is 0: line 1: the first line must be a positive integer n, but it is '0'
PASS  invalid input, n is negative: line 1: the first line must be a positive integer n, but it is '-2'
PASS  invalid input, too few person lines: n = 2, so there must be 4 person lines (2 men, then 2 women), but there are 3
PASS  invalid input, too many person lines: n = 2, so there must be 4 person lines (2 men, then 2 women), but there are 5
PASS  invalid input, man listed twice: line 3: Adam appears more than once as a person among the men (also on line 2)
PASS  invalid input, man's list too short: line 2: man Adam lists 1 name, but must list all 2 women
PASS  invalid input, man lists a woman twice: line 2: man Adam lists Beth more than once
PASS  invalid input, man lists an unknown name: line 2: man Adam lists Zoe, who is not one of the women
PASS  invalid input, woman lists a woman: line 4: woman Beth lists Cara, who is not one of the men

49 passed, 0 failed
```

The exit code is 1 if any test fails, 0 otherwise.

## Screenshots

The `screenshots` folder has one screenshot of each required run, taken in a Windows Command Prompt. The exact command is shown above its output in each one.

| Problem | Screenshots |
|---|---|
| 1. Merge sort | [small](screenshots/p1_merge_sort_small.png) · [medium](screenshots/p1_merge_sort_medium.png) · [large](screenshots/p1_merge_sort_large.png) |
| 1. Quick sort | [small](screenshots/p1_quick_sort_small.png) · [medium](screenshots/p1_quick_sort_medium.png) · [large](screenshots/p1_quick_sort_large.png) |
| 1. Insertion sort | [small](screenshots/p1_insertion_sort_small.png) · [medium](screenshots/p1_insertion_sort_medium.png) · [large](screenshots/p1_insertion_sort_large.png) |
| 2. Radix sort | [small](screenshots/p2_radix_sort_small.png) · [medium](screenshots/p2_radix_sort_medium.png) · [large](screenshots/p2_radix_sort_large.png) |
| 3. Stable matching | [ten](screenshots/p3_marraige_ten.png) · [badInput](screenshots/p3_badInput.png) · [hundred](screenshots/p3_marriage_hundred.png) · [thousand](screenshots/p3_marraige_thousand.png) |

**Small, medium, ten and badInput:** the program's whole output is shown.

**Large, hundred and thousand:** the output is too long for one window. So the program's output is written to its file in `output/`, and the screenshot shows the start and end of that file, as the assignment allows. For the matching files, each input line has 100 or 1,000 names, so those first lines are cut to 95 characters for display.

## How each problem was approached

Every problem was solved with the same six steps, and each problem section below follows them:

1. **Understand the problem.** List every requirement and rule, and decide how the code will meet each one.
2. **Work a small example by hand,** to be sure the idea is right before writing code.
3. **Design:** choose the algorithm and the data structures.
4. **Write the core function first and test it on its own,** for example `merge_sort([12, -5, 7, 0])` typed into Python. A bug found here can only be in the algorithm.
5. **Add input and output.** Read the file, report bad input clearly, and print in the required format.
6. **Test thoroughly.** Use the input files, edge cases, and comparison with simple, obviously correct methods. That is `run_tests.py`.

## Problem 1: Merge sort, quick sort and insertion sort

### Step 1: Understand the problem

| Requirement | How the code meets it |
|---|---|
| Three programs, one per algorithm | `merge_sort.py`, `quick_sort.py`, `insertion_sort.py`, each with one sort function |
| No `sort()`, `sorted()` or library code | Every comparison and move is written by hand. `run_tests.py` scans the code to prove it. |
| Read a file named on the command line, never ask for input | `sys.argv[1]` is the file. There is no `input()` anywhere. |
| Integers may be negative and repeat | Values are read with `int()`, which accepts negatives. All three algorithms handle equal values. |
| Print the input in file order, then the sorted values | The sort function gets a *copy* of the list, so the original can be printed first. |
| State the quick sort pivot rule | Median of three; see Step 4. |

All four sorting programs (including Problem 2) read and print the same way. So that code is written once, in `sort_io.py`, and each program file only holds its algorithm.

### Step 2: The shared input and output code (`sort_io.py`)

**Reading the file.** The function needs to handle real files safely: blank lines are skipped, and a line that is not an integer must give a clear message, not a crash.

```python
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
```

Why it is written this way:

- **`try` / `except OSError`.** A missing file would otherwise stop the program with a long Python traceback. `fail()` prints one `Error: ...` line and exits with code 1 instead.
- **`encoding="utf-8-sig"`.** This also accepts files saved by Windows tools that put a byte-order mark at the start, which would otherwise make the first line fail to read as an integer.
- **`enumerate(lines, start=1)`.** This keeps the line number, so the error message can say exactly which line is wrong.
- **`non_negative`.** Radix sort (Problem 2) only works for values of 0 or more. It shares this function and switches the check on.

**Printing the values.** 500 values printed one per line would scroll off the screen. They are printed in right-aligned columns, as many per row as fit in 80 characters, so even the large file stays readable in a screenshot:

```python
    width = max(len(str(value)) for value in values)
    per_row = max(1, (LINE_WIDTH + 1) // (width + 1))     # each value takes width + 1 space
```

**Running a sort.** `run()` is the `main` of every sorting program:

```python
    print_values("Input values (in file order):", values)
    print()
    print_values("Sorted values:", sort_function(list(values)))
```

`sort_function(list(values))` passes a **copy**. Quick sort and insertion sort sort the list they are given in place. Without the copy, the input could not be printed in its original order. Here it is printed first anyway, but the copy keeps `values` safe whatever the sort function does.

### Step 3: Merge sort (`merge_sort.py`)

**The idea.** Split the list into two halves, sort each half (with merge sort itself), then **merge** the two sorted halves. Merging is easy because both halves are sorted: the smallest remaining value is always at the front of one of them.

**By hand** with `[12, -5, 7, 0]`:

```
split:  [12, -5]          [7, 0]
split:  [12]  [-5]        [7]  [0]        one value each: already sorted
merge:  [-5, 12]          [0, 7]
merge:  [-5, 0, 7, 12]    compare -5 with 0 -> -5; 12 with 0 -> 0; 12 with 7 -> 7; then 12
```

**The code:**

```python
def merge_sort(values):
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    return merge(left, right)
```

- **`if len(values) <= 1: return values`** is the base case. A list of 0 or 1 values is already sorted, and without this check the recursion would never stop.
- **`values[:middle]` and `values[middle:]`** are the two halves. Splitting in the middle, not at the first value, means the list halves at every level. So there are only about log₂ n levels: 9 levels for 500 values.

```python
def merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
```

- **`i` and `j`** mark the smallest value not yet used in each half. Each step moves exactly one value into `merged`, so merging takes O(n).
- **`<=` instead of `<`:** on a tie the value from the *left* half goes first. Left values came earlier in the input, so equal values keep their original order. This is what makes merge sort **stable**, and `run_tests.py` checks it.
- **`extend(left[i:])` and `extend(right[j:])`:** when one half runs out, the rest of the other half is already sorted and larger than everything merged so far, so it is added as it is.

Merging `[-5, 7, 12]` with `[0, 4, 7]` gives `[-5, 0, 4, 7, 7, 12]`.

**Complexity:** O(n log n) in every case (log n levels × O(n) merging per level). Extra memory is O(n), for the halves and the merged lists.

### Step 4: Quick sort (`quick_sort.py`)

**The idea.** Pick a **pivot** value and **partition** the list: values smaller than the pivot go to the left and larger ones to the right. The pivot is then in its final place, and the two sides are sorted the same way. Unlike merge sort, all the work happens *before* the recursion, and no merging is needed.

Three design decisions make this quick sort robust, and each one fixes a real weakness of the simple version.

**Decision 1: the pivot rule is median of three.**

```python
def median_of_three(values, lo, hi):
    a, b, c = values[lo], values[(lo + hi) // 2], values[hi]
    if a <= b <= c or c <= b <= a:
        return b
    if b <= a <= c or c <= a <= b:
        return a
    return c
```

*Why:* the simplest rule, "use the last value", always picks the largest value when the input is already sorted. Each partition then removes only one value, so sorting takes O(n²) time and recurses n levels deep. I tested this: a last-value quick sort crashes with Python's `RecursionError` on just **2,000 sorted values**. The median of the first, middle and last values is close to the true middle for sorted, reversed and random input alike.

**Decision 2: a three-way partition (`<`, `==`, `>` the pivot).**

```python
def partition(values, lo, hi, pivot):
    lt, i, gt = lo, lo, hi
    while i <= gt:
        if values[i] < pivot:
            values[lt], values[i] = values[i], values[lt]
            lt += 1
            i += 1
        elif values[i] > pivot:
            values[i], values[gt] = values[gt], values[i]
            gt -= 1                  # the value swapped in from gt is not looked at yet
        else:
            i += 1
    return lt, gt
```

*Why:* the input files contain repeated values. A two-way partition puts values equal to the pivot on one side, so a list with many copies of one value gets badly unbalanced partitions. The three-way partition collects **all** copies of the pivot in the middle, where they are finished, so repeats make quick sort faster, not slower.

While it runs, the range is split into four parts. Each step looks at `values[i]` and moves it into the right part:

```
values[lo .. lt-1]    < pivot
values[lt .. i-1]     == pivot
values[i  .. gt]      not looked at yet
values[gt+1 .. hi]    > pivot
```

Notice the `> pivot` case does **not** move `i` forward. The value swapped in from position `gt` has not been looked at yet, so it must be checked in the next step.

For `sorting/small.txt` the first, middle and last values are 12, 7 and 15, so the pivot is **12**. One partition gives:

```
[-5, 7, 0, 7, -5, -1, 7, -21, 4, 0,   12,   99, 18, 15, 33]
 <------------ < 12 ------------>   == 12   <--- > 12 --->
```

**Decision 3: recurse into the shorter part, loop on the longer part.**

```python
    while lo < hi:
        pivot = median_of_three(values, lo, hi)
        lt, gt = partition(values, lo, hi, pivot)
        if lt - lo < hi - gt:
            sort_range(values, lo, lt - 1)      # shorter part: recursion
            lo = gt + 1                         # longer part: next loop pass
        else:
            sort_range(values, gt + 1, hi)
            hi = lt - 1
```

*Why:* each recursive call is on a part at most half the size of the current range, so the recursion is at most about log₂ n levels deep, even if the pivots are poor. Python stops at about 1,000 levels. On 20,000 sorted values this quick sort reaches a depth of only **9**.

**Complexity:** O(n log n) on average, O(n²) in the worst case (very unlikely with median of three). It uses O(log n) memory for the recursion and sorts in place. Quick sort is **not** stable: partitioning swaps values over long distances.

### Step 5: Insertion sort (`insertion_sort.py`)

**The idea.** The front of the list is the sorted part. Take the next value and **insert** it into the sorted part, moving larger values one place to the right to make room, like sorting playing cards in your hand.

**By hand** with `[12, -5, 7, 0]` (the sorted part is before the `|`):

```
[12 | -5, 7, 0]     insert -5: 12 moves right            -> [-5, 12 | 7, 0]
[-5, 12 | 7, 0]     insert 7:  12 moves right            -> [-5, 7, 12 | 0]
[-5, 7, 12 | 0]     insert 0:  12 and 7 move right       -> [-5, 0, 7, 12]
```

**The code:**

```python
    for k in range(1, len(values)):
        value = values[k]
        j = k - 1
        while j >= 0 and values[j] > value:
            values[j + 1] = values[j]       # move the larger value one place right
            j -= 1
        values[j + 1] = value               # the gap is where value belongs
```

- **`for k in range(1, ...)` starts at 1,** because a sorted part of one value is already sorted.
- **`value = values[k]`** saves the value first, because moving the larger values right overwrites position `k`.
- **Shifting instead of swapping:** each larger value moves one place right with a single assignment, and `value` is written once, into the gap. That takes half the writes of swapping it back step by step.
- **`values[j] > value` uses strict `>`,** so the loop stops at an equal value. Equal values are never passed over, which makes insertion sort **stable**.
- **`j >= 0` comes first** in the condition, so `values[j]` is never read with `j = -1`. In Python, `values[-1]` is the *last* value, so reading it would be a silent bug rather than an error.

**Complexity:** O(n²) in the worst case (reversed input: every value moves to the front) and O(n) when the input is already sorted. It uses no extra memory. Insertion sort is the simplest of the three and the fastest on small or nearly sorted lists, but the slowest on large random ones.

### Step 6: The input files

| File | Values | Contents |
|---|---|---|
| `sorting/small.txt` | 15 | Written by hand: 4 negatives, two zeros, and repeats (−5 twice, 7 three times) |
| `sorting/medium.txt` | 50 | Random integers from −100 to 100 (fixed seed 526); 3 values repeat |
| `sorting/large.txt` | 500 | Random integers from −1000 to 1000; 55 values repeat |

### Step 7: Testing

All three algorithms pass the same checks in `run_tests.py`: more than 1,500 random and edge-case lists, the three input files, and error messages for bad files. On top of that, merge sort and insertion sort are checked for **stability**: values are tagged with their original position and must come out in tag order when equal. Quick sort is also run on 20,000 sorted, reversed and equal values.

| | Merge sort | Quick sort | Insertion sort |
|---|---|---|---|
| Time, typical | O(n log n) | O(n log n) | O(n²) |
| Time, worst | O(n log n) | O(n²), unlikely | O(n²) |
| Time, sorted input | O(n log n) | O(n log n) | O(n) |
| Extra memory | O(n) | O(log n) | O(1) |
| Stable | yes | no | yes |

## Problem 2: Radix sort

### Step 1: Understand the problem

| Requirement | How the code meets it |
|---|---|
| Least-significant-digit (LSD) radix sort | Sort by the ones digit first, then tens, hundreds, ... |
| Each digit pass must be a stable sort written by hand | `counting_sort_by_digit` is a counting sort that places equal digits in arrival order |
| Choose and state a base | **Base 10**, so each pass sorts by one ordinary decimal digit. This is easy to follow and check by hand. |
| Only non-negative integers | `read_integers(path, non_negative=True)` reports a negative value as an error |
| Files with repeats and with different digit counts | `radix/small.txt` has 7, 42 and 9001; values in the larger files have 1 to 6 digits |

### Step 2: Why LSD works, and why each pass must be stable

LSD radix sort never compares two numbers directly. It sorts by one digit at a time, starting from the **last** digit. After the pass for a digit, the numbers are in order by their last digits up to that one.

**Stability is what makes this work.** Take 25 and 21:

```
pass 1 (ones digit):  1 < 5, so            21, 25
pass 2 (tens digit):  both have tens digit 2, a tie
    stable pass:      keeps the order      21, 25   correct
    unstable pass:    may swap them        25, 21   wrong
```

In the tens pass, the two numbers tie. The only thing that still knows 21 < 25 is the order the ones pass left them in. A stable pass keeps that order, so the work of the earlier passes is never lost.

### Step 3: One stable digit pass: counting sort (`counting_sort_by_digit`)

```python
def counting_sort_by_digit(values, place):
    counts = [0] * BASE
    for value in values:
        counts[(value // place) % BASE] += 1

    starts = [0] * BASE          # starts[d]: next free index for a value with digit d
    for digit in range(1, BASE):
        starts[digit] = starts[digit - 1] + counts[digit - 1]

    result = [0] * len(values)
    for value in values:
        digit = (value // place) % BASE
        result[starts[digit]] = value
        starts[digit] += 1
    return result
```

- **`(value // place) % BASE`** extracts one digit. `place` is 1, 10, 100, ... For 9001 and `place = 1000`, `9001 // 1000 = 9` and `9 % 10 = 9`.
- **Count first.** `counts[d]` is how many values have digit `d`. With the counts known, every value's final position can be worked out without comparing values.
- **`starts`** says where each digit's block begins. Digit-0 values start at index 0, digit-1 values right after all the digit-0 values, and so on. Each start is the previous start plus the previous count.
- **Place values from left to right,** and move `starts[digit]` forward after each one. Values with the same digit go into their block in the order they arrive. **That order is exactly what makes the pass stable.**

Each pass takes O(n + BASE) time and never compares two values.

### Step 4: The passes (`radix_sort`)

```python
    if not values:
        return []
    largest = max(values)
    place = 1                    # 1, 10, 100, ...: the digit sorted by in this pass
    while largest // place > 0:
        values = counting_sort_by_digit(values, place)
        place *= BASE
    return values
```

- **`largest = max(values)`** decides how many passes are needed: one per digit of the largest value. `max` finds one value; it does not sort.
- **`while largest // place > 0`** stops after the largest value's highest digit. A file of only zeros needs no passes, and the loop handles that correctly.
- **Numbers with fewer digits need no special case.** In the hundreds pass, 42 simply has digit 0, so it goes before every value with a non-zero hundreds digit, which is correct.

**Trace on `radix/small.txt`** (computed by the program; the largest value 9001 has 4 digits, so 4 passes):

```
input:           7  42 9001    0  315  42    8 1200  56    7  999   10    3  42  670
after ones:      0 1200   10  670 9001  42   42   42    3  315   56    7    7   8  999
after tens:      0 1200 9001    3    7   7    8   10  315   42   42   42   56 670  999
after hundreds:  0 9001    3    7    7   8   10   42   42   42   56 1200  315 670  999
after thousands: 0    3    7    7    8  10   42   42   42   56  315  670  999 1200 9001
```

After the tens pass, `10` comes before `315`. They tie on tens digit 1, and the ones pass had already put `10` first, so the stable tens pass keeps it there. After the thousands pass, the list is fully sorted.

### Step 5: Input files and testing

| File | Values | Contents |
|---|---|---|
| `radix/small.txt` | 15 | Written by hand: 1- to 4-digit values (7, 42, 9001), 0, and repeats (42 three times, 7 twice) |
| `radix/medium.txt` | 50 | 1- to 5-digit values; 5 values repeat |
| `radix/large.txt` | 500 | 1- to 6-digit values; 52 values repeat |

`run_tests.py` checks the final result on more than 1,500 random lists. It also checks **every single pass** for stability: after a pass, values with the same digit must be in the same order as before it. A negative value in the input gives an error message instead of a wrong result.

**Complexity:** O(d × (n + BASE)) time for d digits, so 6 passes for `radix/large.txt`. Extra memory is O(n + BASE). Radix sort is stable.

## Problem 3: Stable matching with Gale-Shapley

### Step 1: Understand the problem

| Requirement | How the code meets it |
|---|---|
| Men propose in order of preference, never twice to the same woman | `next_choice[m]` points at the next woman on man m's list and only moves forward |
| A woman accepts if free, trades up if she prefers the new man, otherwise rejects | Three branches in the main loop, one per case |
| Output: the input, then `<man> <woman>` in the order the **women** appear | After the input, a loop over the women in file order prints each one's partner |
| An invalid file prints an error saying what is wrong and never crashes | All checks raise `InputError` with a message. `main()` catches it, prints it and exits with code 1. |
| Run on the supplied files | Files kept with their original names in `marriage/`; results compared with the supplied answer files |

### Step 2: Work the example by hand

The assignment's example, with man 0 (Adam) proposing first:

```
Adam proposes to Beth   Beth is free                          -> Adam-Beth
Dave proposes to Beth   Beth prefers Dave (her 1st) to Adam   -> Dave-Beth, Adam is free again
Adam proposes to Cara   Cara is free                          -> Adam-Cara
nobody is free: done after 3 proposals                           Dave Beth / Adam Cara
```

The program gives the same result, and it is in `marriage/assignment_example.txt` as a test.

### Step 3: Choose the data structures

The key design decision is to turn every name into a **number**, its position in the file: man 0 is the first man, woman 0 the first woman. Then every lookup during the algorithm is a list index.

| Data | Structure | Why |
|---|---|---|
| Men's preferences | `men_prefs[m]`: a list of woman numbers, best first | A man proposes down his list in order, so a list is the natural shape |
| Women's rankings | `women_rank[w][m]`: the position of man m in woman w's list (0 = her favourite) | A woman must compare two men constantly. With ranks it is one `<` comparison, O(1). Searching her list instead would cost O(n) per proposal. |
| Current matches | `partner[w]`: the man matched to woman w, or `None` | The question asked at every proposal is "who is she with?" |
| How far each man has got | `next_choice[m]`: an index into `men_prefs[m]` | Guarantees he never proposes to the same woman twice, and finds his next choice in O(1) |
| Unmatched men | `free_men`: a list used as a stack (`pop` / `append` at the end) | Adding and removing are both O(1). The assignment says the order men are chosen in does not change the result. |

Numbers instead of names also matter for size. The thousand file holds 2 million names. As lists of small integers, the rankings take far less memory than dictionaries keyed by name strings would.

The rank table is built once, while reading. If woman w lists man m at position p, then `women_rank[w][m] = p`:

```python
    for person in people[n:]:
        rank = [0] * n
        for position, m in enumerate(preference_list(person, man_number, "woman", "men")):
            rank[m] = position
        women_rank.append(rank)
```

### Step 4: Check the input before using it

The checks go from the most basic to the most detailed. Each stops at the first problem with a message that includes the line number:

1. **`read_people`** checks that the first non-blank line is a positive integer n, and that exactly 2n person lines follow. It catches `badInput.txt`, which has 23 person lines instead of 20.
2. **`check_unique_names`** checks that no name appears twice as a person. This comes before the list check, because checking a list against "the n women" needs the n women's names to be known and distinct.
3. **`preference_list`** checks that each man lists exactly the n women and each woman exactly the n men: right count, no unknown name, no name twice.

```python
class InputError(Exception):
    """The input file is invalid. The message says what is wrong."""
```

*Why a custom exception:* a check deep inside the reading code can stop everything with `raise InputError("...")`. `main()` catches only this kind of error, prints `Error in <file>: <message>` and exits with code 1. Real programming errors still show a traceback, while bad input never does.

**A finding about duplicate names.** The assignment says every name is different. But the supplied `marriage_hundred.txt` has a man *and* a woman named **Leslie**, and `marraige_thousand.txt` reuses 80 names (Ashley, Chris, Kelly, ...) for both a man and a woman. The supplied answers treat these files as valid: `hundred_ans.txt` contains both `Leslie Leah` (Leslie the man) and `Tanner Leslie` (Leslie the woman). Within one sex, every name is unique.

Such a name is not ambiguous, because a man's list only ever names women and a woman's list only names men. So `check_unique_names` checks the men and the women **separately**:

```python
    check_unique_names(people[:n], "men")
    check_unique_names(people[n:], "women")
```

A person repeated within one sex is still an error. The supplied files run and give exactly the supplied answers.

### Step 5: The algorithm

```python
    while free_men:
        m = free_men.pop()
        if next_choice[m] == n:             # proposed to every woman (impossible with
            continue                        # complete lists, but stops the loop safely)
        w = men_prefs[m][next_choice[m]]    # the best woman he has not proposed to yet
        next_choice[m] += 1
        current = partner[w]
        if current is None:                 # she is unmatched: she accepts
            partner[w] = m
        elif women_rank[w][m] < women_rank[w][current]:
            partner[w] = m                  # she prefers m: she trades up,
            free_men.append(current)        # and her old partner is unmatched again
        else:
            free_men.append(m)              # she rejects m; he tries his next choice later
    return partner
```

Line by line:

- **`while free_men`** is step 2 of the assignment: keep going while some man is unmatched.
- **`next_choice[m] == n`** is the assignment's second condition ("has not yet proposed to every woman"). With complete lists it never happens (see Step 7), but the check keeps the loop correct even so.
- **`w = men_prefs[m][next_choice[m]]`** is the best woman he has not proposed to yet, because his list is in preference order and `next_choice` only moves forward.
- **The three branches** are exactly the assignment's three cases. In the trade-up case the old partner goes back on the stack. In the reject case `m` goes back on the stack and proposes to his next choice later.
- **`free_men = list(range(n - 1, -1, -1))`** puts man 0 on top, so the men start in file order. Any order gives the same final matching.

**Complexity:** each proposal moves one man one place down his list, so there are at most n² proposals, each O(1). Reading the input is O(n²) too, so the whole program is O(n²), the same as the size of the input. Actual proposal counts are much lower than n²: 22 for n = 10, 510 for n = 100, and **7,574 for n = 1000** (out of a possible 1,000,000). The thousand file runs in about 1 second.

### Step 6: The output

The input is printed first (every non-blank line), then the couples. Looping over the women in file order gives the required order directly:

```python
    for w, woman in enumerate(women):
        print(f"{men[partner[w]]} {woman}")
```

### Step 7: Why the final matching is stable

**Everyone ends up matched.** Once a woman receives a proposal she stays matched; she only ever trades up. Suppose a man were rejected by all n women. Then all n women would have received proposals, so all n would be matched, but to only n − 1 other men. That is impossible, so every man is matched before he runs out of women.

**No blocking pair exists.** Suppose man M and woman W prefer each other to their partners. M proposes in order of preference, so he proposed to W *before* he reached his final partner. W either rejected him or later left him for someone she preferred. Either way she ended up with a man she prefers to M, because women only trade up. That contradicts "W prefers M to her partner", so no such pair exists and the matching is stable.

**It is the best stable matching for every man.** Gale and Shapley proved that with men proposing, every man gets the best partner he can have in *any* stable matching. That is why the result does not depend on the order men are chosen in. `run_tests.py` confirms it on 400 small random inputs by listing every possible matching, keeping the stable ones, and checking that each man's Gale–Shapley partner is his best among them.

### Step 8: Results

| Input | n | Result | Proposals |
|---|---|---|---|
| `assignment_example.txt` | 2 | Dave Beth / Adam Cara, as in the assignment | 3 |
| `marraige_ten.txt` | 10 | same as the `ten.txt` section of `Marriage_answers.txt` | 22 |
| `marriage_hundred.txt` | 100 | same as `hundred_ans.txt` | 510 |
| `marraige_thousand.txt` | 1000 | same as `marriage_thousand_ans.txt` | 7,574 |
| `badInput.txt` | – | `Error in marriage/badInput.txt: n = 10, so there must be 20 person lines (10 men, then 10 women), but there are 23` | – |

## Interesting aspects

- **Measuring why quick sort needs care.** A textbook last-value quick sort fails with a `RecursionError` on only 2,000 sorted values. Median-of-three pivots, a three-way partition and shorter-part-first recursion together let this version sort 20,000 sorted, reversed or identical values with a recursion depth of 9.
- **Stability is tested, not just claimed.** Merge sort's `<=`, insertion sort's strict `>` and the left-to-right placement in each radix pass are the single details that make each algorithm stable. The tests tag equal values with their original positions to prove it.
- **The tests use no library sorting either.** A result is accepted if it never decreases and holds the same values as the input, checked by counting. So the tests can't hide a mistake behind the very functions the assignment forbids.
- **The supplied data contradicted the rules.** The hundred and thousand files reuse names for a man and a woman, against "every name in the file is different". The supplied answers show the files are meant to be valid, so names are checked within each sex. That is exactly what keeps the data unambiguous.
- **Ranks turn each comparison into one step.** Building `women_rank` once (O(n²)) makes every one of the up to n² comparisons a single list lookup. Searching a woman's list each time would make the algorithm O(n³).
- **Far fewer proposals than the worst case.** n = 1000 allows up to 1,000,000 proposals, but the supplied file needs only 7,574, and the program finishes in about 1 second.
