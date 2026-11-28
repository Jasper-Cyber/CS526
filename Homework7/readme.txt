CS526 Homework 7
Jia Chen
================================================================================

CONTENTS

  1. Files and how to run
  2. Problem 1 - Merge sort, quick sort and insertion sort
  3. Problem 2 - Radix sort
  4. Problem 3 - Stable matching with the Gale-Shapley algorithm
  5. Testing
  6. Screenshots

README.md has the same information with a detailed, step-by-step explanation
of why each part of the code is written the way it is.

No library sorting or priority-queue code is used anywhere (no sort(),
sorted(), heapq). Every program reads its input from a file named on the
command line and never asks for input while it runs.


================================================================================
1. FILES AND HOW TO RUN
================================================================================

  sort_io.py           reading and printing shared by the four sorting programs
  merge_sort.py        Problem 1
  quick_sort.py        Problem 1
  insertion_sort.py    Problem 1
  radix_sort.py        Problem 2
  stable_matching.py   Problem 3
  run_tests.py         tests all three problems (section 5)

  sorting/             Problem 1 inputs: small.txt (15), medium.txt (50),
                       large.txt (500); outputs in sorting/output/
  radix/               Problem 2 inputs: small.txt (15), medium.txt (50),
                       large.txt (500); outputs in radix/output/
  marriage/            Problem 3: the supplied input and answer files, plus
                       assignment_example.txt; outputs in marriage/output/

Requirements: Python 3.6 or newer, nothing to install.

Open a terminal in the Homework7 folder:

    cd path/to/CS526/Homework7

The commands in each section below work the same in Windows PowerShell,
Command Prompt, Git Bash, macOS and Linux. On macOS and Linux, type python3
instead of python if python is not found.

An invalid input file (missing file, a line that is not an integer, a
negative value for radix sort, or a bad stable-matching file) gets an
"Error: ..." message saying what is wrong, never a Python traceback.


================================================================================
2. PROBLEM 1 - MERGE SORT, QUICK SORT AND INSERTION SORT
================================================================================

Exact commands
--------------
    python merge_sort.py sorting/small.txt
    python merge_sort.py sorting/medium.txt
    python merge_sort.py sorting/large.txt
    python quick_sort.py sorting/small.txt
    python quick_sort.py sorting/medium.txt
    python quick_sort.py sorting/large.txt
    python insertion_sort.py sorting/small.txt
    python insertion_sort.py sorting/medium.txt
    python insertion_sort.py sorting/large.txt

Each program prints the input values in file order, then the sorted values.
Example:

    Merge sort: sorting/small.txt (15 values)

    Input values (in file order):
     12  -5   7   0  33  -5  18   7 -21   4  99   0  -1   7  15

    Sorted values:
    -21  -5  -5  -1   0   0   4   7   7   7  12  15  18  33  99

Input files
-----------
  sorting/small.txt    15 values, written by hand: negatives, zeros and
                       repeats (-5 twice, 7 three times, 0 twice)
  sorting/medium.txt   50 random values from -100 to 100 (3 values repeat)
  sorting/large.txt    500 random values from -1000 to 1000 (55 values repeat)

Merge sort: how it merges
-------------------------
Merge sort splits the list into two halves, sorts each half with merge sort
(a list of 0 or 1 values is already sorted), then MERGES the two sorted
halves. Merging keeps one index into each half, pointing at its smallest
unused value. Each step copies the smaller of the two into the result; on a
tie it takes the value from the left half, so equal values keep their
original order (merge sort is stable). When one half runs out, the rest of
the other half is added as it is.
    Example: merge [-5, 7, 12] and [0, 4, 7]  ->  [-5, 0, 4, 7, 7, 12]
Time O(n log n) in every case; extra memory O(n).

Quick sort: how it partitions around its pivot
----------------------------------------------
PIVOT RULE: median of three, the median of the first, middle and last values
of the part being sorted. (For sorting/small.txt: 12, 7 and 15 give pivot 12.)
A first- or last-value pivot makes already-sorted input the worst case: such
a quick sort crashed with Python's RecursionError on just 2,000 sorted values.

PARTITION: a three-way partition rearranges the part into three groups,
values smaller than the pivot, equal to it, and larger than it. One pass
from left to right keeps four regions:

    [ < pivot | == pivot | not looked at yet | > pivot ]

A smaller value is swapped to the end of the "<" region, a larger value is
swapped to the front of the ">" region, and an equal value stays in the
middle. The equal values are then in their final place, and only the "<" and
">" groups are sorted further. Collecting all copies of the pivot in one pass
means repeated values make quick sort faster, not slower.

For sorting/small.txt, the first partition around 12 gives
    [-5, 7, 0, 7, -5, -1, 7, -21, 4, 0]  [12]  [99, 18, 15, 33]

The program recurses into the shorter group and loops on the longer one, so
the recursion is at most about log2(n) levels deep (9 levels for 20,000
sorted values). Time O(n log n) on average, O(n^2) in the (unlikely) worst
case; sorts in place; not stable.

Insertion sort: how it inserts each value into the sorted part
-------------------------------------------------------------
The front of the list is the sorted part (at first, just the first value).
Each step takes the next value, saves it, and moves every larger value in
the sorted part one place to the right until the gap reaches the spot where
the value belongs; the value is written into that gap. Only strictly larger
values move, so equal values keep their order (stable).
    [12 | -5, 7, 0] -> [-5, 12 | 7, 0] -> [-5, 7, 12 | 0] -> [-5, 0, 7, 12]
Time O(n^2) in the worst case, O(n) for already-sorted input; no extra memory.


================================================================================
3. PROBLEM 2 - RADIX SORT
================================================================================

Exact commands
--------------
    python radix_sort.py radix/small.txt
    python radix_sort.py radix/medium.txt
    python radix_sort.py radix/large.txt

Output: the input values in file order, then the sorted values (same format
as Problem 1).

Input files
-----------
  radix/small.txt    15 values, written by hand: 1 to 4 digits (7, 42, 9001),
                     0, and repeats (42 three times, 7 twice)
  radix/medium.txt   50 values with 1 to 5 digits (5 values repeat)
  radix/large.txt    500 values with 1 to 6 digits (52 values repeat)

BASE (RADIX): 10. Each pass sorts by one ordinary decimal digit, which is
easy to follow and check by hand.

How radix sort works
--------------------
Least-significant-digit (LSD) radix sort never compares two numbers. It
sorts the whole list by the ones digit, then by the tens digit, then by the
hundreds, and so on up to the highest digit of the largest value. A number
with fewer digits has digit 0 in the higher places. After the pass for a
digit, the list is in order by the last digits up to that one, so after the
last pass it is fully sorted.

Each pass is a counting sort that I wrote myself (counting_sort_by_digit):
  1. Count how many values have each digit 0-9.
  2. From the counts, work out where each digit's block starts in the result
     (digit 0 at index 0, digit 1 right after all the digit-0 values, ...).
  3. Go through the values from left to right and put each one at the next
     free place in its digit's block.
Each pass takes O(n + 10) time; d passes for d-digit values: O(d * (n + 10)).

Trace for radix/small.txt (largest value 9001, so 4 passes):
    after ones:      0 1200 10 670 9001 42 42 42 3 315 56 7 7 8 999
    after tens:      0 1200 9001 3 7 7 8 10 315 42 42 42 56 670 999
    after hundreds:  0 9001 3 7 7 8 10 42 42 42 56 1200 315 670 999
    after thousands: 0 3 7 7 8 10 42 42 42 56 315 670 999 1200 9001

Why each digit pass must be stable
----------------------------------
A pass only looks at one digit, so numbers with the same digit TIE. The only
thing that still knows their correct order is the order the earlier passes
left them in. A stable pass keeps tied values in that order, so the earlier
passes' work is never lost. Example with 25 and 21:
    ones pass:  1 < 5, so the order becomes   21, 25
    tens pass:  both have tens digit 2 (a tie)
        stable:    keeps 21, 25   (correct)
        unstable:  may give 25, 21 (wrong)
My counting sort is stable because step 3 places values with the same digit
in the order they arrive.


================================================================================
4. PROBLEM 3 - STABLE MATCHING WITH THE GALE-SHAPLEY ALGORITHM
================================================================================

Exact commands
--------------
    python stable_matching.py marriage/marraige_ten.txt
    python stable_matching.py marriage/badInput.txt
    python stable_matching.py marriage/marriage_hundred.txt > marriage/output/marriage_hundred_stable_matching.txt
    python stable_matching.py marriage/marraige_thousand.txt > marriage/output/marraige_thousand_stable_matching.txt

The program prints the input, then one "<man> <woman>" line per couple, in
the order the women appear in the input. The hundred and thousand outputs
include the whole input (13.6 MB for the thousand file), so they are written
to a file; the start and end can be shown with
    PowerShell:              Get-Content <file> -TotalCount 5   and   -Tail 5
    Git Bash, macOS, Linux:  head -5 <file>   and   tail -5 <file>

Results:
  marraige_ten.txt       same as the ten.txt section of Marriage_answers.txt
  marriage_hundred.txt   same as hundred_ans.txt
  marraige_thousand.txt  same as marriage_thousand_ans.txt (about 1 second)
  badInput.txt           Error in marriage/badInput.txt: n = 10, so there must
                         be 20 person lines (10 men, then 10 women), but there
                         are 23
  assignment_example.txt the assignment's n = 2 example: Dave Beth / Adam Cara

The code
--------
Every name is turned into a number, its position in the file (man 0 is the
first man, woman 0 the first woman), so each lookup is a list index.

  Men's preferences   men_prefs[m]: list of woman numbers, best first. A man
                      proposes down this list in order.
  Women's rankings    women_rank[w][m]: the position of man m in woman w's
                      list (0 = her favourite). Built once while reading, so
                      she can compare two men with one "<" in O(1) instead of
                      searching her list.
  Current matches     partner[w]: the man matched to woman w, or None.
  Unmatched men       free_men: a list used as a stack (pop/append at the
                      end, both O(1)). The order men are taken in does not
                      change the result.
  Next proposal       next_choice[m]: how far man m has got down his list, so
                      he never proposes to the same woman twice.

Main loop: pop an unmatched man m; he proposes to the woman
w = men_prefs[m][next_choice[m]], and next_choice[m] moves on. If w is free,
she accepts. If she prefers m
to her partner (smaller rank), she trades up and her old partner goes back
on the stack. Otherwise she rejects m and he goes back on the stack. The loop
ends when the stack is empty. At most n^2 proposals, each O(1): O(n^2) in
total. The supplied files need 22, 510 and 7,574 proposals for n = 10, 100
and 1000.

Invalid input: the checks raise an InputError with a message; main() prints
"Error in <file>: <message>" and exits with code 1 (no traceback). Checked:
the first non-blank line is a positive integer n; there are exactly 2n person
lines; no name appears twice as a person; each man lists exactly the n women
and each woman exactly the n men, each once.

Note on duplicate names: the supplied marriage_hundred.txt has a man and a
woman both named Leslie, and marraige_thousand.txt reuses 80 names (Ashley,
Chris, ...) for both a man and a woman, although the assignment says every
name is different. The supplied answers treat these files as valid (for
example hundred_ans.txt has both "Leslie Leah" and "Tanner Leslie"), and the
names are unambiguous because a man's list only names women and a woman's
list only names men. So names are checked for repeats within the men and
within the women separately. A person repeated within one sex is an error.

Why the final matching is stable
--------------------------------
Everyone is matched: a woman who has received a proposal stays matched (she
only trades up). If a man were rejected by all n women, all n women would be
matched, but to only n - 1 other men, which is impossible.

No blocking pair: suppose man M and woman W prefer each other to their
partners. M proposes in order of preference, so he proposed to W before he
reached his final partner. W rejected him then, or left him later, for a man
she prefers; and since women only trade up, her final partner is someone she
prefers to M. That contradicts "W prefers M to her partner". So no blocking
pair exists, and the matching is stable.

With men proposing, every man gets the best partner he can have in any
stable matching (Gale and Shapley), which is why the result is the same
whatever order the men are taken in.


================================================================================
5. TESTING
================================================================================

    python run_tests.py

(about 7 seconds; result: 49 passed, 0 failed)

It checks:
  - the rules: no sort(), sorted(), heapq, bisect, queue or input() in any
    program (by reading the code with Python's ast module);
  - more than 1,500 random and edge-case lists for each sort, and that merge
    sort, insertion sort and every radix pass are stable;
  - quick sort on 20,000 sorted, reversed and equal values;
  - every program on every input file (the outputs are saved in the output/
    folders), including that the input is printed in file order;
  - Gale-Shapley on 400 small random inputs against every possible matching
    (stable, and best for every man), and the supplied files against the
    supplied answers;
  - error messages for badInput.txt and 11 more kinds of invalid input.
A result counts as sorted if it never decreases and has exactly the same
values as the input, so the tests use no library sorting either.


================================================================================
6. SCREENSHOTS
================================================================================

The screenshots folder has one screenshot per run, taken in a Windows
Command Prompt. Each one shows the exact command above its output.

  Problem 1 (9)   p1_merge_sort_small.png      p1_merge_sort_medium.png
                  p1_merge_sort_large.png      p1_quick_sort_small.png
                  p1_quick_sort_medium.png     p1_quick_sort_large.png
                  p1_insertion_sort_small.png  p1_insertion_sort_medium.png
                  p1_insertion_sort_large.png
  Problem 2 (3)   p2_radix_sort_small.png      p2_radix_sort_medium.png
                  p2_radix_sort_large.png
  Problem 3 (4)   p3_marraige_ten.png          p3_badInput.png
                  p3_marriage_hundred.png      p3_marraige_thousand.png

Small, medium, ten and badInput: the whole output is shown.
Large, hundred and thousand: the output is too long for one window, so it is
written to its file in output/ and the screenshot shows the start and end of
that file (Get-Content -TotalCount and -Tail), as the assignment allows. For
the matching files, the first lines (100 or 1,000 names each) are cut to 95
characters for display.
