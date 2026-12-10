CS526 Final Exam
Jia Chen
================================================================================

CONTENTS

  1. Files and how to run
  2. Problem 1 - The longest ski run
  3. Problem 2 - Save the village from flooding
  4. Problem 3 - Paving the park trails using Kruskal's algorithm
  5. Testing
  6. Screenshots

README.md has the same information with a detailed, step-by-step explanation
of why each part of the code is written the way it is.

Every program reads its input from a file named on the command line, or from
standard input redirected from a file. No program ever asks the user for
input while it runs.


================================================================================
1. FILES AND HOW TO RUN
================================================================================

  shared_io.py         input handling shared by the three programs
  ski.py               Problem 1
  flood.py             Problem 2
  kruskal.py           Problem 3
  run_tests.py         tests all three problems (section 5)

  ski-inputs/          Problem 1: ski_input1.txt - ski_input8.txt;
                       outputs in ski-inputs/output/
  flood_inputs/        Problem 2: flood_1.txt - flood_12.txt;
                       outputs in flood_inputs/output/
  park_resources/      Problem 3: park_input1.txt - park_input8.txt;
                       outputs in park_resources/output/
  screenshots/         the 28 screenshots (section 6)
  final.txt            the assignment, with the answer key

Requirements: Python 3.7 or newer, nothing to install.

Open a terminal in the Final folder:

    cd path/to/CS526/Final

The commands in each section below work the same in Windows PowerShell,
Command Prompt, Git Bash, macOS and Linux. On macOS and Linux, type python3
instead of python if python is not found.

Standard input works too, as in the assignment's answer key:

    Command Prompt, Git Bash, macOS, Linux:
        python ski.py < ski-inputs/ski_input1.txt
    PowerShell (it has no "<"):
        Get-Content ski-inputs/ski_input1.txt | python ski.py

Both ways give exactly the same output. Started in a terminal with neither a
file name nor redirected input, a program does not wait: it prints a message
with the command to use.

An invalid input file (missing file, a word instead of a number, the wrong
number of values, crack times out of order, an unknown site name) gets one
"Error: ..." line saying what is wrong, never a Python traceback.


================================================================================
2. PROBLEM 1 - THE LONGEST SKI RUN  (ski.py)
================================================================================

Exact commands
--------------
    python ski.py ski-inputs/ski_input1.txt
    python ski.py ski-inputs/ski_input2.txt
    python ski.py ski-inputs/ski_input3.txt
    python ski.py ski-inputs/ski_input4.txt
    python ski.py ski-inputs/ski_input5.txt
    python ski.py ski-inputs/ski_input6.txt
    python ski.py ski-inputs/ski_input7.txt
    python ski.py ski-inputs/ski_input8.txt

Results (all the same as the answer key):

    ski_input1.txt    4 x 5          9
    ski_input2.txt    8 x 8         10
    ski_input3.txt  300 x 400      273
    ski_input4.txt    1 x 1          0
    ski_input5.txt    3 x 4          0     (every altitude is 7)
    ski_input6.txt    6 x 6         35
    ski_input7.txt    1 x 12         5
    ski_input8.txt 1000 x 1000     761     (about 3 seconds)

Add --show to also print one longest run:

    python ski.py ski-inputs/ski_input1.txt --show

    9
    One longest run (10 cells), as altitudes:
      15 -> 13 -> 12 -> 11 -> 10 -> 8 -> 7 -> 5 -> 3 -> 1
    at (row, column), counted from 1:
      (3,3) (4,4) (3,5) (3,4) (2,3) (1,2) (1,3) (2,2) (3,1) (4,1)

How the mountain becomes a graph
--------------------------------
  - Vertices: one per cell.
  - Edges: from each cell to each of its 8 neighbours that is STRICTLY lower.

Every edge goes downhill, so a path can never return to a cell: the graph has
no cycles (it is a directed acyclic graph). A ski run is a path in this
graph, so the answer is the longest path in a DAG.

The heart of the algorithm (dynamic programming)
------------------------------------------------
best[c] is the length of the longest run that STARTS at cell c:

    best[c] = 1 + max(best[d] for each lower neighbour d of c)
              (0 if c has no lower neighbour)
    answer  = the largest best[c]

The order the cells are processed in
------------------------------------
best[c] needs the final values of all of c's lower neighbours. So the cells
are processed from the LOWEST altitude to the HIGHEST: every lower neighbour
has a lower altitude, so it is always done first. This order is a
topological order of the graph (every edge's end comes before its start).

Worked example (the assignment's mountain) and its best values:

     4   8   7   9   8               0  4  3  4  0
     6   5  10  12  11               3  2  5  7  5
     3   6  15  11  12               1  3  9  6  7
     1   4   9  13  10               0  2  4  8  0

The 15 gets 9 because its lower neighbour 13 has 8. 9 is the largest, so the
answer is 9.

The linear representation used by the code
------------------------------------------
  - The grid is stored as ONE flat list, with an extra border of cells all
    around it. Cell (i, j) is at index (i + 1) * (n + 2) + (j + 1), so its 8
    neighbours are always at the same 8 offsets (-(n+2)-1, -(n+2), ..., +1,
    +(n+2)+1). The border means edge cells need no bounds checks.
  - The cells are sorted by altitude: the processing order above.
  - best starts at -1 everywhere, and border cells keep -1. Cells of the same
    altitude are processed as one group: all of their values are computed
    first and only then stored. So when a cell is processed, every neighbour
    with a value of 0 or more is strictly lower, and all the others hold -1.
    The formula becomes a plain 1 + max of the 8 neighbours, with no
    altitude comparisons. This made the 1000 x 1000 file about a third
    faster.
  - The grouping is also what keeps equal altitudes from counting as a step:
    ski_input5.txt (all 7s) gives 0.

Complexity: O(mn log mn) time for sorting the cells, plus O(mn) for the DP
(8 neighbours per cell); O(mn) memory.


================================================================================
3. PROBLEM 2 - SAVE THE VILLAGE FROM FLOODING  (flood.py)
================================================================================

Exact commands
--------------
    python flood.py flood_inputs/flood_1.txt
    python flood.py flood_inputs/flood_2.txt
    python flood.py flood_inputs/flood_3.txt
    python flood.py flood_inputs/flood_4.txt
    python flood.py flood_inputs/flood_5.txt
    python flood.py flood_inputs/flood_6.txt
    python flood.py flood_inputs/flood_7.txt
    python flood.py flood_inputs/flood_8.txt
    python flood.py flood_inputs/flood_9.txt
    python flood.py flood_inputs/flood_10.txt
    python flood.py flood_inputs/flood_11.txt
    python flood.py flood_inputs/flood_12.txt

Results (all the same as the answer key):

    flood_1.txt        2 cracks   SAFE 4
    flood_2.txt        3 cracks   FLOOD at time 1 with 11
    flood_3.txt        5 cracks   SAFE 19
    flood_4.txt        4 cracks   FLOOD at time 7 with 51
    flood_5.txt       10 cracks   SAFE 207
    flood_6.txt     1000 cracks   FLOOD at time 439 with 200844
    flood_7.txt     1000 cracks   SAFE 939866
    flood_8.txt   980000 cracks   FLOOD at time 293654 with 1001542  (about 1 s)
    flood_9.txt   975000 cracks   SAFE 293118                        (about 2 s)
    flood_10.txt 1000000 cracks   SAFE 471404420                     (about 2 s)
    flood_11.txt       3 cracks   SAFE 0
    flood_12.txt       5 cracks   FLOOD at time 3 with 50

Add --trace to also print every time unit. For flood_2.txt:

    Time 0: cracks of size 7, 8 appear; fix the size 8 crack; water = 0 + 7 - 2 = 5
    Time 1: a crack of size 9 appears; fix the size 9 crack; water = 5 + 8 - 2 = 11

    FLOOD
    1
    11

The heart of the algorithm: which crack to fix
----------------------------------------------
In every time unit, fix the LARGEST unfixed crack, then follow the rules:
add the sizes of the unfixed cracks to the water, subtract the drain (never
below 0), and stop with FLOOD if the water reaches the threshold.

Why this choice gives the least flooding
----------------------------------------
All unfixed cracks grow by 1 at the same time, so they never change order:
a larger crack stays at least as large as long as both are unfixed.

Take any plan that, at some time t, fixes a crack x while a larger crack y
is unfixed. Swap them: fix y at time t, and x at the time the plan was going
to fix y. Before t and after that time the same cracks are unfixed. In
between, x is unfixed instead of y, and x is never larger than y, so the
water added in each time unit is less or equal. The new water level,
max(0, water + unfixed - drain), never goes down when the old level or the
unfixed total goes up, so the swapped plan's water is never higher at any
time unit.

Repeating such swaps turns any plan into largest-first without ever raising
the water. So largest-first has the LOWEST water level of all plans at EVERY
time unit:
  - if it floods at time t, every plan has at least as much water at time t,
    so the village cannot be saved;
  - if it is safe, its highest water level is the lowest possible.

run_tests.py confirms this on 1,500 small dams by trying every possible order
of fixing the cracks.

The time optimizations used for the large files
-----------------------------------------------
A direct simulation is too slow for two reasons, and two supplied files
expose them:
  - flood_10.txt builds up a backlog of 10,000 unfixed cracks. Growing every
    unfixed crack in every time unit means about 5 billion size updates. A
    literal simulation did not finish in 100 seconds.
  - flood_11.txt has cracks at times 0, 987654321 and 998998998: about 999
    million time units, of which only 3 have a crack to fix.

  1. A key that never changes. At time t, a crack that appeared at time a
     with size s has size s + (t - a) = (s - a) + t. The key s - a is fixed,
     and the same t is added to every crack, so the largest crack is always
     the one with the largest key. The keys go into a heap (heapq, negated
     so the largest is on top) once and are never updated. Each fix costs
     O(log n), and "every crack grows by 1" is just t = t + 1.
  2. A running sum. key_sum, the sum of the unfixed cracks' keys, is updated
     when a crack is added or fixed. The total size of the unfixed cracks is
     then key_sum + (number unfixed) * t, in O(1) instead of adding up the
     backlog every time unit.
  3. Skipping idle time. When no crack is left to fix, the water only drains
     until the next crack appears. k idle time units are drained in one step,
     max(0, water - drain * k). Every other time unit fixes a crack, so at
     most n time units are simulated, however far apart the times are.
  4. Fast reading. The file is read at once as bytes and split, and the
     numbers are converted with map(int, ...): a million cracks in about
     0.7 seconds.

Complexity: O(n log n) time, O(n) memory. flood_10.txt takes about 2 seconds.


================================================================================
4. PROBLEM 3 - PAVING THE PARK TRAILS USING KRUSKAL'S ALGORITHM  (kruskal.py)
================================================================================

Exact commands
--------------
    python kruskal.py park_resources/park_input1.txt
    python kruskal.py park_resources/park_input2.txt
    python kruskal.py park_resources/park_input3.txt
    python kruskal.py park_resources/park_input4.txt
    python kruskal.py park_resources/park_input5.txt
    python kruskal.py park_resources/park_input6.txt
    python kruskal.py park_resources/park_input7.txt
    python kruskal.py park_resources/park_input8.txt

Output for park_input1.txt (the assignment's example):

    Trails to pave:
      Gate Lake 2
      Ridge Falls 2
      Lodge Barn 3
      Lake Barn 4
      Falls Camp 5
      Barn Ridge 7
    Total cost: 23

All eight outputs are the same as the answer key: total costs 23, 0, 15,
"Cannot connect all sites", 22, 56, 52 and 230.

How the union-find structure works
----------------------------------
It keeps the sites in groups that are already connected by paved trails.
Each group is a tree stored in a list: parent[x] is x's parent, and the root
(which is its own parent) names the group. Sites are numbered by their
position on line 1, so these are list indexes.

  find(x)      Follow parent links up to the root and return it. Path
               compression: every site passed on the way is then linked
               straight to the root, so the next find from it takes 1 step.
  union(a, b)  Find both roots. If they are the same, return False. Else put
               the root of the smaller tree under the root of the larger one
               (union by size, which keeps every tree at most log2 n tall),
               lower the count of groups by 1, and return True.

How it detects a cycle
----------------------
A trail between a and b closes a cycle exactly when a and b are already
connected, because there is already a path between them. That is exactly
when find(a) == find(b): union returns False and the trail is skipped. This
also skips a trail from a site to itself (Lake Lake 1 in park_input6.txt)
and any later copy of a pair that is already connected.

The heart of the algorithm
--------------------------
  1. Sort the trails by cost with sorted(). It is stable, so trails of equal
     cost keep their input order, as the assignment requires.
  2. Go through them from cheapest to most expensive. Stop as soon as every
     site is connected (only one group is left).
  3. For each trail, call union(a, b). If it returns True, the trail joins
     two groups: pave it (print it as written in the input). If it returns
     False, it would close a cycle: skip it.
  4. If more than one group is left at the end, print
     "Cannot connect all sites". Otherwise print the total cost.

The cheapest trail that joins two groups is always safe to pave: any set of
trails that connects everything must cross from one group to the rest, and
this is the cheapest crossing (the cut property).

Worked example, park_input1.txt, trails in order of cost:

    Gate Lake 2      pave     (7 groups -> 6)
    Ridge Falls 2    pave     (-> 5)
    Lodge Barn 3     pave     (-> 4)
    Lake Barn 4      pave     (-> 3)
    Lodge Lake 5     skip: Lodge and Lake are already connected, a cycle
    Falls Camp 5     pave     (-> 2)
    Gate Lodge 6     skip: a cycle
    Ridge Camp 6     skip: a cycle
    Barn Ridge 7     pave     (-> 1: every site is connected, so stop)

Barn Falls 8, Lake Ridge 9 and Gate Camp 12 are never looked at. A park
with one site (park_input2.txt) is connected from the start, so no trail is
paved and the total cost is 0.

Complexity: O(E log E) for sorting E trails, plus nearly O(1) per union-find
operation.


================================================================================
5. TESTING  (run_tests.py)
================================================================================

    python run_tests.py

It takes about 20 seconds. It checks:

  1. The rules: no program calls input(), and each imports only what it is
     allowed (kruskal.py imports only sys and shared_io, so no networkx or
     other library graph or union-find code).
  2. Random tests against slow but obviously correct methods:
     - ski.py: 2,000 random mountains, compared with following every
       downhill path from every cell;
     - flood.py: 3,000 random dams, compared with a literal simulation of
       every time unit that grows every crack; and 1,500 small dams on which
       every possible order of fixing is tried: none is better than
       largest-first;
     - kruskal.py: 2,000 random parks (repeated pairs, trails from a site to
       itself, parks that cannot be connected), compared with the cheapest
       of every spanning tree; 5,000 random unions compared with simple
       labels; and a check that no trail is tried after every site is
       connected.
  3. Every supplied file, run twice: with the file name and with the file
     redirected to standard input. Both outputs must be the same and match
     the answer key at the end of final.txt exactly. The output is saved
     in the folder's output/ subfolder.
  4. For every ski file, the run printed by --show must be a real run of the
     reported length.
  5. Fifteen invalid files and a missing file must each give an error
     message, never a traceback.

Result:

    64 passed, 0 failed

The exit code is 1 if any test fails, 0 otherwise.


================================================================================
6. SCREENSHOTS
================================================================================

The screenshots folder has one screenshot of each of the 28 required runs,
taken in a Windows Command Prompt. Each shows the exact command from the
sections above and the program's whole output.

    p1_ski_input1.png - p1_ski_input8.png       Problem 1 (8 screenshots)
    p2_flood_1.png    - p2_flood_12.png         Problem 2 (12 screenshots)
    p3_park_input1.png - p3_park_input8.png     Problem 3 (8 screenshots)
