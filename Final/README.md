# CS526 Final Exam
### Jia Chen
## Introduction

This Final exam has three problems, all written in Python 3. The answers for everything are in a directory named `Final`.

Every program follows the input rule: it reads a file named on the command line, or standard input redirected from a file, and never asks the user for anything while it runs. Problem 3 uses its own union-find, with no `networkx` or other library graph code. `run_tests.py` checks both rules automatically.

| Problem | Program | What it does |
|---|---|---|
| 1. The longest ski run | `ski.py` | Finds the longest path down an m × n mountain where every step goes to one of the 8 neighbouring cells and that cell is strictly lower. Dynamic programming over the cells in order of altitude. |
| 2. Save the village from flooding | `flood.py` | Simulates the dam, fixing the largest unfixed crack in every time unit, and prints `SAFE` with the highest water level, or `FLOOD` with the time and water level. Finishes the 1,000,000-crack files in about 2 seconds. |
| 3. Paving the park trails | `kruskal.py` | Kruskal's algorithm with a hand-written union-find: the cheapest set of trails that connects every site. |

`shared_io.py` holds the input handling the three programs share: reading a file or standard input, and turning bad input into one `Error: ...` line instead of a crash.

For each problem, this README explains the steps followed to solve it and **why each piece of code is written the way it is**. `readme.txt` is the plain-text readme the assignment asks for. It has the exact commands and a summary of these explanations.

**Contents:** [How to run](#how-to-run) · [Running all the tests](#running-all-the-tests) · [Screenshots](#screenshots) · [How each problem was approached](#how-each-problem-was-approached) · [Problem 1](#problem-1-the-longest-ski-run) · [Problem 2](#problem-2-save-the-village-from-flooding) · [Problem 3](#problem-3-paving-the-park-trails-with-kruskals-algorithm) · [Interesting aspects](#interesting-aspects)

### Folder layout

```
Final/
|-- shared_io.py           input handling shared by the three programs
|-- ski.py                 Problem 1
|-- flood.py               Problem 2
|-- kruskal.py             Problem 3
|-- run_tests.py           tests all three problems
|-- readme.txt             plain-text readme required by the assignment
|-- README.md              this file
|-- final.txt              the assignment, including the answer key run_tests.py checks against
|-- .gitignore             keeps Python's __pycache__ folder out of git
|-- screenshots/           the 28 screenshots of the programs running
|-- ski-inputs/            Problem 1: the supplied ski_input1.txt - ski_input8.txt
|   `-- output/              the outputs, written by run_tests.py
|-- flood_inputs/          Problem 2: the supplied flood_1.txt - flood_12.txt
|   `-- output/
`-- park_resources/        Problem 3: the supplied park_input1.txt - park_input8.txt
    `-- output/
```

The three input folders have the names the problems' answer key uses.

## How to run

### Requirements

- **Python 3.7 or newer.** Check with `python --version`.
- **Nothing to install.** Only the Python standard library is used.

### Step 1: Open a terminal in the `Final` folder

```
cd path/to/CS526/Final
```

### Step 2: Run a program with its input file

Every program takes one input file name. These commands work the same in Windows PowerShell, Command Prompt, Git Bash, macOS and Linux. On macOS and Linux, type `python3` if `python` is not found. They are the commands shown in the screenshots.

**Problem 1:**

```
python ski.py ski-inputs/ski_input1.txt
python ski.py ski-inputs/ski_input2.txt
python ski.py ski-inputs/ski_input3.txt
python ski.py ski-inputs/ski_input4.txt
python ski.py ski-inputs/ski_input5.txt
python ski.py ski-inputs/ski_input6.txt
python ski.py ski-inputs/ski_input7.txt
python ski.py ski-inputs/ski_input8.txt
```

**Problem 2:**

```
python flood.py flood_inputs/flood_1.txt
python flood.py flood_inputs/flood_2.txt
...
python flood.py flood_inputs/flood_12.txt
```

**Problem 3:**

```
python kruskal.py park_resources/park_input1.txt
python kruskal.py park_resources/park_input2.txt
...
python kruskal.py park_resources/park_input8.txt
```

**Standard input works too.** The answer key in the assignment redirects the file instead, and that gives the same output:

| Shell | Command |
|---|---|
| Command Prompt, Git Bash, macOS, Linux | `python ski.py < ski-inputs/ski_input1.txt` |
| PowerShell (it has no `<`) | `Get-Content ski-inputs/ski_input1.txt \| python ski.py` |

If a program is started in Command Prompt, PowerShell or a macOS or Linux terminal with neither a file name nor redirected input, it does not wait for typing. It stops with a message that shows the command to use.

### Example output

The output is exactly in the assignment's format. `python ski.py ski-inputs/ski_input1.txt`:

```
9
```

`python flood.py flood_inputs/flood_2.txt`:

```
FLOOD
1
11
```

`python kruskal.py park_resources/park_input1.txt`:

```
Trails to pave:
  Gate Lake 2
  Ridge Falls 2
  Lodge Barn 3
  Lake Barn 4
  Falls Camp 5
  Barn Ridge 7
Total cost: 23
```

### Optional: seeing how the answer was found

Two programs take an extra option that prints more after the required output. The required output itself is unchanged.

`python ski.py ski-inputs/ski_input1.txt --show` prints one longest run:

```
9
One longest run (10 cells), as altitudes:
  15 -> 13 -> 12 -> 11 -> 10 -> 8 -> 7 -> 5 -> 3 -> 1
at (row, column), counted from 1:
  (3,3) (4,4) (3,5) (3,4) (2,3) (1,2) (1,3) (2,2) (3,1) (4,1)
```

`python flood.py flood_inputs/flood_1.txt --trace` prints every time unit before the answer:

```
Time 0: cracks of size 7, 8 appear; fix the size 8 crack; water = 0 + 7 - 3 = 4
Time 1: fix the size 8 crack; water = 4 + 0 - 3 = 1

SAFE
4
```

### Invalid input

A bad file gets one line saying what is wrong, and exit code 1, never a Python traceback. For example:

```
Error: a 2 x 2 mountain needs 4 altitudes, but the file has 3
Error: the cracks must be in non-decreasing order of time, but crack 2 (line 5) appears at 1, after 4
Error: line 2: Pond is not one of the sites on line 1
```

## Running all the tests

```
python run_tests.py
```

It takes about 20 seconds and checks five things:

1. **The rules.** It reads each program's code with Python's `ast` module. No program may call `input()`, and each may import only what it is allowed: `kruskal.py` imports nothing but `sys` and `shared_io`, so it cannot be using a library graph or union-find.
2. **Random tests against slow but obviously correct methods.**
   - **Ski:** 2,000 random mountains, compared with following every downhill path from every cell.
   - **Flood:** 3,000 random dams, compared with a literal simulation that steps through every time unit and grows every crack by 1. Also 1,500 small dams on which **every possible order** of fixing the cracks is tried: none may keep the water lower, or flood later, than largest-first.
   - **Kruskal:** 2,000 random parks with repeated pairs, trails from a site to itself, and parks that cannot be connected, compared with the cheapest of every spanning tree. Also 5,000 random unions compared with simple labels, and a check that the program stops as soon as every site is connected.
3. **The supplied files and the answer key.** It runs every program on every supplied input, twice: with the file name, and with the file redirected to standard input. Both outputs must be the same and match the answer key at the end of `final.txt` exactly. The output is saved in the folder's `output/` subfolder.
4. **The ski runs are real.** For every ski input, the run printed by `--show` must be a real path: every step to a neighbouring, strictly lower cell, with the length the program reports.
5. **Invalid input.** Fifteen bad files (an empty file, a word instead of a number, the wrong number of values, times out of order, an unknown site and more) and a missing file must each produce an error message, never a traceback.

Expected output:

```
Rules
PASS  shared_io.py: no input(); imports only sys
PASS  ski.py: no input(); imports only itertools, shared_io, sys
PASS  flood.py: no input(); imports only heapq, shared_io, sys
PASS  kruskal.py: no input(); imports only shared_io, sys

Problem 1: the longest ski run
PASS  ski.py: 2,000 random mountains (up to 5 x 5, many equal altitudes) match following every downhill path
PASS  ski.py ski-inputs/ski_input1.txt: 9, same as the answer key  ->  ski-inputs/output/ski_input1_ski.txt
PASS  ski.py ski-inputs/ski_input1.txt --show: the 10-cell run it prints is real (each cell a lower neighbour of the one before)
...       (the same two lines for ski_input2 - ski_input8: 10, 273, 0, 0, 35, 5, 761)

Problem 2: the flood
PASS  flood.py: 3,000 random dams give the same result as simulating every time unit and growing every crack, as the rules say
PASS  flood.py: 1,500 small dams: no order of fixing the cracks floods later or keeps the water lower than largest-first
PASS  flood.py flood_inputs/flood_1.txt: SAFE 4, same as the answer key  ->  flood_inputs/output/flood_1_flood.txt
PASS  flood.py flood_inputs/flood_2.txt: FLOOD 1 11, same as the answer key  ->  flood_inputs/output/flood_2_flood.txt
...       (flood_3 - flood_12)

Problem 3: Kruskal's algorithm
PASS  kruskal.py: 2,000 random parks (repeated pairs, self-trails, unconnectable sites) match the cheapest of every spanning tree
PASS  kruskal.py: union-find agrees with simple labels over 5,000 random unions
PASS  kruskal.py: stops as soon as every site is connected (the supplied parks and 500 random ones)
PASS  kruskal.py park_resources/park_input1.txt: Total cost: 23, same as the answer key  ->  park_resources/output/park_input1_kruskal.txt
...       (park_input2 - park_input8)

Invalid input gets an error message, not a traceback
PASS  ski.py: empty file  ->  Error: the first two lines must be m (rows) and n (columns)
PASS  ski.py: m is a word  ->  Error: m, the number of rows (line 1), must be an integer, but it is 'four'
...       (13 more bad files, then a missing file for each program)

64 passed, 0 failed
```

The exit code is 1 if any test fails, 0 otherwise.

The tests were themselves tested: deliberately broken copies of the programs all failed. The broken versions fixed the smallest crack instead of the largest, drained one time unit too few, let a cell step to an equal neighbour, skipped the cycle check, or kept going after every site was connected.

## Screenshots

The `screenshots` folder has one screenshot of each of the 28 required runs, taken in a Windows Command Prompt. Each one shows the exact command and the program's whole output.

| Problem | Screenshots |
|---|---|
| 1. Ski | [1](screenshots/p1_ski_input1.png) · [2](screenshots/p1_ski_input2.png) · [3](screenshots/p1_ski_input3.png) · [4](screenshots/p1_ski_input4.png) · [5](screenshots/p1_ski_input5.png) · [6](screenshots/p1_ski_input6.png) · [7](screenshots/p1_ski_input7.png) · [8](screenshots/p1_ski_input8.png) |
| 2. Flood | [1](screenshots/p2_flood_1.png) · [2](screenshots/p2_flood_2.png) · [3](screenshots/p2_flood_3.png) · [4](screenshots/p2_flood_4.png) · [5](screenshots/p2_flood_5.png) · [6](screenshots/p2_flood_6.png) · [7](screenshots/p2_flood_7.png) · [8](screenshots/p2_flood_8.png) · [9](screenshots/p2_flood_9.png) · [10](screenshots/p2_flood_10.png) · [11](screenshots/p2_flood_11.png) · [12](screenshots/p2_flood_12.png) |
| 3. Kruskal | [1](screenshots/p3_park_input1.png) · [2](screenshots/p3_park_input2.png) · [3](screenshots/p3_park_input3.png) · [4](screenshots/p3_park_input4.png) · [5](screenshots/p3_park_input5.png) · [6](screenshots/p3_park_input6.png) · [7](screenshots/p3_park_input7.png) · [8](screenshots/p3_park_input8.png) |

## How each problem was approached

Every problem was solved with the same six steps, and each problem section below follows them:

1. **Understand the problem.** List every requirement and rule, and decide how the code will meet each one.
2. **Work a small example by hand,** to be sure the idea is right before writing code.
3. **Design:** choose the algorithm and the data structures, and argue why the algorithm is correct.
4. **Write the core function first and test it on its own,** for example `ski.longest_run(4, 5, [...])` typed into Python. A bug found here can only be in the algorithm.
5. **Add input and output.** Read the file or standard input, report bad input clearly, and print in the required format.
6. **Test thoroughly** with the supplied files and the answer key, edge cases, and comparison with slow but obviously correct methods. That is `run_tests.py`.

## Problem 1: The longest ski run

### Step 1: Understand the problem

| Requirement | How the code meets it |
|---|---|
| Each step goes to one of 8 neighbours (horizontal, vertical, diagonal) | The 8 neighbours of a cell are at 8 fixed offsets in a flat list; see Step 4 |
| Each cell must be **strictly** lower than the one before | Cells of equal altitude never count as a step; see Step 5 |
| Print the number of cells on the path **minus one** | `best[c]` counts steps, so a cell with no lower neighbour has 0 |
| Up to 1000 × 1000 = 1,000,000 cells | O(mn log mn) time; the largest supplied file takes about 3 seconds |
| Altitudes fit in 32 bits | Python integers have no size limit; `ski_input7.txt` uses 2,147,483,647 |

### Step 2: Work the example by hand

The assignment's mountain, with one longest run marked from 15 down to 1:

```
 4   8*  7*  9   8           best: the longest run that starts at each cell
 6   5* 10* 12  11              0  4  3  4  0
 3* 6  15* 11* 12*              3  2  5  7  5
 1*  4   9  13* 10              1  3  9  6  7
                                0  2  4  8  0
```

The run is 15 → 13 → 12 → 11 → 10 → 8 → 7 → 5 → 3 → 1: 10 cells, so the answer is 9. The table on the right is what the program computes: the length of the longest run that **starts** at each cell. Each value is 1 more than the largest value among that cell's lower neighbours. For example, 15 (row 3, column 3) gets 9, because its lower neighbour 13 has 8. The answer is the largest value in the table.

### Step 3: Design: the mountain as a graph

- **Vertices:** one per cell.
- **Edges:** an edge from each cell to each of its 8 neighbours that is **strictly lower**.

Every edge goes downhill, so following edges can never come back to a cell: **the graph has no cycles** (it is a DAG). A ski run is a path in this graph, so the problem is the longest path in a DAG, which dynamic programming solves:

```
best[c] = 1 + max(best[d] for each lower neighbour d of c)      (0 if c has no lower neighbour)
answer  = max(best[c] for every cell c)
```

**The processing order.** `best[c]` needs the final values of all of c's lower neighbours, so they must be computed first. Processing the cells **from the lowest altitude to the highest** guarantees that: every lower neighbour has a lower altitude, so it comes earlier. This order is a **topological order** of the graph: every edge's end comes before its start.

The hint's "useful linear representation and arrangement" is exactly this: the grid is flattened into one list (Step 4), and the cells are arranged in order of altitude.

### Step 4: The code (`run_lengths`)

**A flat list with a border.**

```python
    width = n + 2
    altitude = [0] * ((m + 2) * width)
    for i in range(m):
        start = (i + 1) * width + 1
        altitude[start:start + n] = altitudes[i * n:(i + 1) * n]
```

- Cell (i, j) is stored at index `(i + 1) * width + (j + 1)`. Then its 8 neighbours are always at the same 8 offsets: `-width - 1`, `-width`, `-width + 1`, `-1`, `+1`, `width - 1`, `width`, `width + 1`.
- **Why the border of extra cells:** a cell on the edge of the mountain also has 8 "neighbours" in the list, but the ones outside the mountain are border cells, which never count. So no `if 0 <= i < m` bounds checks are needed: 8 million fewer checks on the 1000 × 1000 file. Without the border, the cell at the end of one row would wrongly be a neighbour of the cell at the start of the next.

**The order.**

```python
    cells = [(i + 1) * width + j for i in range(m) for j in range(1, n + 1)]
    order = sorted(cells, key=altitude.__getitem__)      # lowest cells first
```

`sorted` with the altitude as the key gives the topological order from Step 3. It is the only O(mn log mn) step. The assignment has no rule against sorting in this problem.

**The DP.**

```python
    best = [-1] * len(altitude)
    for _, same_altitude in groupby(order, key=altitude.__getitem__):
        group = list(same_altitude)
        lengths = [1 + max(best[c + nw], best[c + north], best[c + ne], best[c + west],
                           best[c + east], best[c + sw], best[c + south], best[c + se])
                   for c in group]
        for c, length in zip(group, lengths):
            best[c] = length
```

- **`best` starts at -1 everywhere,** and border cells keep -1 forever. A cell not processed yet is higher than or equal to the current cell, so it is not a lower neighbour, and it holds -1 too.
- So when cell c is processed, **every neighbour with a value of 0 or more is strictly lower**, and every other neighbour holds -1. `1 + max(...)` of the 8 neighbours is then exactly the formula from Step 3. A cell with no lower neighbour gets `1 + (-1) = 0`.
- **No altitude comparisons are needed in the loop.** A first version compared `altitude[d] < altitude[c]` for each neighbour. Replacing the 8 comparisons with one `max` of 8 values cut the DP on the 1000 × 1000 file from 3.2 to 2.1 seconds.

### Step 5: Equal altitudes

**Why the cells are grouped by altitude** (`groupby`): two neighbouring cells with the same altitude must not count as a step. If they were processed one at a time, the second would see the first's value (0 or more) and treat it as lower. So all cells of one altitude compute their values first, and only then are the values stored. `ski_input5.txt`, a 3 × 4 mountain of only 7s, tests this: the answer is 0.

### Step 6: Results and complexity

| Input | Size | Answer | Time |
|---|---|---|---|
| `ski_input1.txt` | 4 × 5 | 9 (the assignment's example) | 0.1 s |
| `ski_input2.txt` | 8 × 8 | 10 | 0.1 s |
| `ski_input3.txt` | 300 × 400 | 273 | 0.3 s |
| `ski_input4.txt` | 1 × 1 | 0 (one cell, no step) | 0.1 s |
| `ski_input5.txt` | 3 × 4 | 0 (every altitude is 7) | 0.1 s |
| `ski_input6.txt` | 6 × 6 | 35 (every one of the 36 cells is on the run) | 0.1 s |
| `ski_input7.txt` | 1 × 12 | 5 (altitudes up to 2,147,483,647, with equal neighbours) | 0.1 s |
| `ski_input8.txt` | 1000 × 1000 | 761 | about 3 s |

**Complexity:** O(mn log mn) time for the sort, plus O(mn) for the DP (8 neighbours per cell). O(mn) memory.

`one_longest_run`, used by `--show`, walks the run back from the cell with the largest value. From a cell with value k, it steps to a lower neighbour with value k − 1, which must exist because that is where k came from.

## Problem 2: Save the village from flooding

### Step 1: Understand the problem

| Rule | How the code meets it |
|---|---|
| 1. New cracks appear at the start of their time unit | All cracks with `times[k] <= t` are added before the fix |
| 2. Fix one crack (any crack that has appeared) | The largest one; Step 3 proves this is the best choice |
| 3. water = max(0, water + unfixed sizes − drain); flood if it reaches the threshold | `max(0, water + unfixed - drain)` and `water >= threshold` |
| 4. Unfixed cracks grow by 1 at the end of the unit | Never done one by one; see Step 4 |
| Water drains even with no unfixed cracks | Idle time units are drained in one step |
| Up to 1,000,000 cracks | O(n log n); the large files take about 2 seconds |

### Step 2: Work the examples by hand

With `--trace`, the program prints the same steps as the assignment's examples. `flood_2.txt` (threshold 11, drain 2):

```
Time 0: cracks of size 7, 8 appear; fix the size 8 crack; water = 0 + 7 - 2 = 5
Time 1: a crack of size 9 appears; fix the size 9 crack; water = 5 + 8 - 2 = 11

FLOOD
1
11
```

At time 1 the size 7 crack has grown to 8, the new crack is 9, and fixing the larger one still leaves 11 units of water. `flood_12.txt` shows a flood that builds over several time units:

```
Time 0: cracks of size 8, 6, 9, 7, 5 appear; fix the size 9 crack; water = 0 + 26 - 5 = 21
Time 1: fix the size 9 crack; water = 21 + 21 - 5 = 37
Time 2: fix the size 9 crack; water = 37 + 15 - 5 = 47
Time 3: fix the size 9 crack; water = 47 + 8 - 5 = 50
```

The cracks of size 8, 7 and 6 have each grown to 9 by the time they are fixed.

### Step 3: Which crack to fix, and why it gives the least flooding

**Fix the largest unfixed crack in every time unit.**

**Why it is never worse than any other choice.** First, the unfixed cracks all grow by 1 at the same time, so they **never change order**: a crack that is larger now stays at least as large as long as both are unfixed.

Now take any plan that, at some time t, fixes a crack x while a larger crack y is still unfixed. Swap them: fix y at time t, and x at the time the plan was going to fix y.

- Before t and after the swapped time, the same cracks are unfixed, so nothing changes.
- In between, the new plan leaves x unfixed where the old one left y. x is never larger than y, so the water added in each of these time units is **less than or equal**.
- The new water level, max(0, water + unfixed − drain), never goes down when the old water level or the unfixed total goes up. So, time unit by time unit, the new plan's water is never higher than the old plan's.

Repeating such swaps turns any plan into largest-first without ever raising the water at any time. So **largest-first has the lowest water level of all plans at every time unit**. That gives both outputs:

- If largest-first floods at time t, every other plan has at least as much water at time t, so every plan floods by then. The village cannot be saved.
- If largest-first is safe, its highest water level is the lowest any plan can achieve.

`run_tests.py` checks this on 1,500 small dams by trying every possible order of fixing.

### Step 4: The time optimizations

A direct simulation has two slow parts. Two of the supplied files are built to expose exactly these:

| Slow part | Which file exposes it | What `flood.py` does instead |
|---|---|---|
| Growing every unfixed crack by 1 in every time unit, and searching for the largest | `flood_10.txt` builds up a backlog of 10,000 unfixed cracks: about **5 billion** size updates in all | A key that never changes, kept in a heap, and a running sum |
| Simulating every time unit, even when there is nothing to fix | `flood_11.txt` has cracks at times 0, 987,654,321 and 998,998,998: about **999 million** time units, of which 3 have work | Idle stretches are skipped in one step |

A literal simulation, which is in `run_tests.py` for the random tests, did not finish `flood_10.txt` in 100 seconds. `flood.py` takes about 2 seconds.

**Optimization 1: a key that never changes.** A crack that appeared at time a with size s has, at time t, the size s + (t − a), which is **(s − a) + t**. The key s − a is fixed when the crack appears, and the same t is added to every unfixed crack. So the largest crack is always the one with the largest key, and the cracks never need to be updated. The keys go into a heap (`heapq`, with keys negated to get the largest first), so each fix costs O(log n).

**Optimization 2: a running sum.** Step 3 of each time unit needs the total size of the unfixed cracks. Adding them up would cost O(backlog) per time unit. Instead `key_sum`, the sum of the unfixed cracks' keys, is updated as cracks are added and fixed, and the total is `key_sum + (number unfixed) × t` in O(1).

**Optimization 3: skipping idle time.** When nothing is left to fix, the water only drains until the next crack appears. Draining for k time units is `max(0, water - drain × k)`, one step. Every other time unit fixes a crack, so at most n time units are simulated, however far apart the times are.

**Optimization 4: fast reading.** The whole file is read at once as bytes and split into numbers, and the times and sizes are converted with `map(int, ...)`. That reads a million cracks in about 0.7 seconds.

### Step 5: The code (`largest_first`)

```python
    while k < n or heap:
        if not heap and times[k] > t:      # nothing to fix until the next crack appears
            idle = times[k] - t
            water = max(0, water - drain * idle)
            t = times[k]
        while k < n and times[k] <= t:     # 1. the cracks of time unit t appear
            key = sizes[k] - times[k]
            heappush(heap, -key)
            key_sum += key
            k += 1
        key = -heappop(heap)               # 2. fix the largest crack
        key_sum -= key
        unfixed = key_sum + len(heap) * t  # 3. the water: add the unfixed sizes, drain
        water = max(0, water + unfixed - drain)
        if water > highest:
            highest = water
        if water >= threshold:
            return "FLOOD", t, water
        t += 1                             # 4. the unfixed cracks grow: t goes up by 1
    return "SAFE", highest
```

(The `--trace` lines are left out here.)

- **`while k < n or heap`:** the simulation ends when every crack has appeared and been fixed. After that the water only drains, so the highest level cannot change.
- **`-key` in the heap:** Python's `heapq` keeps the smallest item on top, so storing negated keys puts the largest crack on top.
- **Step 4 is just `t += 1`.** Because the size is key + t, moving to the next time unit grows every unfixed crack by 1 at once.
- **`times[k] <= t` and not `== t`:** after an idle jump `t` equals the next crack's time, so `==` would work too, but `<=` can never skip a crack.
- **`max(0, ...)`:** water can't go below zero, as the rules say.
- **The input is checked** to be in non-decreasing order of time, because the simulation relies on it.

### Step 6: Results

| Input | Cracks | Output | Time |
|---|---|---|---|
| `flood_1.txt` | 2 | SAFE 4 (the assignment's example 1) | 0.1 s |
| `flood_2.txt` | 3 | FLOOD at 1 with 11 (example 2) | 0.1 s |
| `flood_3.txt` | 5 | SAFE 19 | 0.1 s |
| `flood_4.txt` | 4 | FLOOD at 7 with 51 | 0.1 s |
| `flood_5.txt` | 10 | SAFE 207 | 0.1 s |
| `flood_6.txt` | 1,000 | FLOOD at 439 with 200,844 | 0.1 s |
| `flood_7.txt` | 1,000 | SAFE 939,866 | 0.1 s |
| `flood_8.txt` | 980,000 | FLOOD at 293,654 with 1,001,542 | about 1 s |
| `flood_9.txt` | 975,000 | SAFE 293,118 | about 2 s |
| `flood_10.txt` | 1,000,000 | SAFE 471,404,420 | about 2 s |
| `flood_11.txt` | 3 | SAFE 0 (999 million time units, 3 with work) | 0.1 s |
| `flood_12.txt` | 5 | FLOOD at 3 with 50 | 0.1 s |

**Complexity:** O(n log n) time, O(n) memory.

## Problem 3: Paving the park trails with Kruskal's algorithm

### Step 1: Understand the problem

| Requirement | How the code meets it |
|---|---|
| Use my own union-find to detect cycles; no library graph or union-find | `class UnionFind` in `kruskal.py`; `run_tests.py` checks its imports |
| Consider trails from cheapest to most expensive; equal costs in input order | `sorted(...)`, which is **stable** and allowed by the assignment |
| Print each paved trail as it appears in the input, in the order accepted | The trail's words are kept and printed joined by single spaces |
| Stop as soon as every site is connected | The loop ends when one set is left; `run_tests.py` checks no trail is tried after that |
| Repeated pairs, names in either order, a trail from a site to itself | All handled by the cycle check; see Step 5 |
| Print `Cannot connect all sites` if impossible; one site costs 0 | More than one set left at the end means unconnectable |

### Step 2: Work the example by hand

`park_input1.txt` (the assignment's example), with the trails in order of cost:

```
Gate Lake 2      pave     7 groups of sites -> 6
Ridge Falls 2    pave     -> 5
Lodge Barn 3     pave     -> 4
Lake Barn 4      pave     -> 3     {Gate, Lake, Barn, Lodge} {Ridge, Falls} {Camp}
Lodge Lake 5     skip     Lodge and Lake are already connected (Lodge-Barn-Lake): a cycle
Falls Camp 5     pave     -> 2
Gate Lodge 6     skip     a cycle
Ridge Camp 6     skip     a cycle (Ridge-Falls-Camp)
Barn Ridge 7     pave     -> 1: every site is connected, so stop
                          Barn Falls 8, Lake Ridge 9 and Gate Camp 12 are never looked at
Total cost: 2 + 2 + 3 + 4 + 5 + 7 = 23
```

`Gate Lake 2` comes before `Ridge Falls 2` because it is earlier in the input. These are the same six trails, in the same order, as the answer key.

### Step 3: The union-find structure and how it detects a cycle

Union-find keeps the sites in **groups that are already connected** by paved trails. Each group is stored as a tree: `parent[x]` is x's parent, and the root of the tree, which is its own parent, names the group.

```python
    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while x != root:              # path compression
            next_up = self.parent[x]
            self.parent[x] = root
            x = next_up
        return root
```

- **`find(x)`** follows parents up to the root, the name of x's group.
- **Path compression:** every node on the way is then linked straight to the root, so the next `find` from any of them takes one step.

```python
    def union(self, a, b):
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False                  # already connected: this trail would close a cycle
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        self.sets -= 1
        return True
```

**How it detects a cycle.** A trail between a and b would close a cycle exactly when a and b are **already connected**, because then there is already a path between them. That is exactly when `find(a) == find(b)`. Then `union` returns `False` and the trail is skipped. Otherwise the two groups become one, and `sets`, the number of groups, goes down by one.

- **Union by size:** the smaller tree goes under the root of the larger one. A site's depth only grows when its tree at least doubles in size, so no tree is taller than log₂ n even before path compression. With both, each operation takes nearly constant time.
- **`sets`** counts the groups. It starts at the number of sites, and every paved trail lowers it by one. It tells the main loop when to stop.

### Step 4: The algorithm (`kruskal`)

```python
    connected = UnionFind(site_count)
    paved = []
    for k in sorted(range(len(trails)), key=lambda k: trails[k][2]):
        if connected.sets == 1:
            break
        a, b, _, _ = trails[k]
        if connected.union(a, b):
            paved.append(k)
    return paved if connected.sets == 1 else None
```

- **Sorting the trail numbers by cost.** `sorted` is **stable**: trails with equal costs keep their input order, which is the assignment's tie rule. Sorting the numbers (indexes) and not the trails keeps each trail's original text available for printing.
- **Why the cheapest trail that joins two groups is always safe to pave:** any connecting set of trails must cross from one group to the rest somehow, and this trail is the cheapest possible crossing. This is the cut property, which is why Kruskal's choice is never a mistake.
- **`if connected.sets == 1: break`** is the rule "stop as soon as every site is connected". It is checked before each trail, so a park with one site pays nothing and looks at no trail.
- **`None`** when more than one group is left after all the trails: some site cannot be reached, so `main` prints `Cannot connect all sites`.

### Step 5: The special cases in the input

| Case | Where | What happens |
|---|---|---|
| One site | `park_input2.txt` | `sets` is already 1: no trail is looked at; `Total cost: 0` |
| A pair listed three times, in both orders | `park_input6.txt` (`Gate Lodge 8`, `Lodge Gate 3`, `Gate Lodge 2`) | The cheapest copy, `Gate Lodge 2`, is paved; the others join an already connected pair and are skipped |
| A trail from a site to itself | `park_input6.txt` (`Lake Lake 1`) | It is the cheapest trail, but `find(a) == find(a)`, so it is skipped as a cycle |
| Sites that cannot be reached | `park_input4.txt` | More than one group is left: `Cannot connect all sites` |
| Equal costs | `park_input3.txt` (every trail costs 5) | Paved in input order |

Site names are turned into numbers (their position on line 1) while reading, so the union-find works on list indexes. A trail that names a site not on line 1, or a line that is not two names and a cost, gets a clear error message.

### Step 6: Results

| Input | Sites | Trails paved | Total cost |
|---|---|---|---|
| `park_input1.txt` | 7 | 6 | 23 |
| `park_input2.txt` | 1 | 0 | 0 |
| `park_input3.txt` | 4 | 3 | 15 |
| `park_input4.txt` | 4 | – | Cannot connect all sites |
| `park_input5.txt` | 6 | 5 | 22 |
| `park_input6.txt` | 4 | 3 | 56 |
| `park_input7.txt` | 8 | 7 | 52 |
| `park_input8.txt` | 20 | 19 | 230 |

**Complexity:** O(E log E) for sorting E trails, plus nearly O(1) per union-find operation. O(V + E) memory for V sites.

## Interesting aspects

- **No comparisons in the ski DP.** Filling `best` with -1 for border cells and not-yet-processed cells, and processing equal altitudes as one group, turns "the best lower neighbour" into a plain `max` of 8 values. That made the 1,000,000-cell DP a third faster.
- **A border instead of bounds checks.** One extra row and column of cells all around the flattened grid gives every cell 8 neighbours at fixed offsets, so edge cells need no special case.
- **A crack size that never needs updating.** Writing a crack's size as (s − a) + t separates the part that differs between cracks from the part that grows. The heap is built once and never re-ordered, and "grow every crack by 1" becomes `t += 1`.
- **Each large flood file defeats a different simple approach.** `flood_10.txt` would need 5 billion crack updates, and `flood_11.txt` nearly a billion time units. `flood.py` handles both in O(n log n) and takes about 2 seconds on the largest file.
- **The greedy choice is proved and tested.** The swap argument in Problem 2 shows largest-first has the lowest water at every time unit, and `run_tests.py` confirms it against every possible order of fixing on 1,500 small dams.
- **A rule that changes no output, tested anyway.** Stopping as soon as every site is connected gives the same output as continuing, because every later trail would be a cycle. So `run_tests.py` replaces the union-find with one that fails if it is used after that point.
- **The answer key is the test oracle.** `run_tests.py` reads the expected outputs straight from the end of `final.txt`, so every supplied file is checked against exactly what the assignment says is correct.
