"""Problem 2: can every crack in the dam be fixed before the village floods?

Usage: python flood.py flood_inputs/flood_1.txt
       python flood.py < flood_inputs/flood_1.txt           (Command Prompt, Git Bash, macOS, Linux)
       python flood.py flood_inputs/flood_1.txt --trace     (also print every time unit)

Input:  n, the flood threshold, the water drained per time unit, then n lines
        "time size", one per crack, in non-decreasing order of time.
Output: SAFE and the highest the floodwaters ever reached, or
        FLOOD, the time unit it happened and the floodwaters at that moment.

In every time unit the largest unfixed crack is fixed (see largest_first).
"""
import sys
from heapq import heappop, heappush

from shared_io import InputError, read_input, run, to_int

EXAMPLE = "python flood.py flood_inputs/flood_1.txt"


def parse(data):
    """Return (threshold, drain, times, sizes); times[k] and sizes[k] describe crack k."""
    tokens = data.split()
    if len(tokens) < 3:
        raise InputError("the first three lines must be n, the threshold and the drain amount")
    n = to_int(tokens[0], "n, the number of cracks (line 1),")
    threshold = to_int(tokens[1], "the threshold (line 2)")
    drain = to_int(tokens[2], "the drain amount (line 3)")
    if n < 0 or threshold < 1 or drain < 1:
        raise InputError(f"n must be 0 or more and the threshold and drain amount positive, "
                         f"but they are {n}, {threshold} and {drain}")
    if len(tokens) - 3 != 2 * n:
        raise InputError(f"n = {n}, so {n} crack lines of 2 numbers ({2 * n} numbers) must "
                         f"follow, but there are {len(tokens) - 3} numbers")
    try:
        times = list(map(int, tokens[3::2]))
        sizes = list(map(int, tokens[4::2]))
    except ValueError:
        for k, token in enumerate(tokens[3:]):
            to_int(token, f"the {'time' if k % 2 == 0 else 'size'} of crack {k // 2 + 1} "
                          f"(line {k // 2 + 4})")
    for k in range(1, n):
        if times[k] < times[k - 1]:
            raise InputError(f"the cracks must be in non-decreasing order of time, but crack "
                             f"{k + 1} (line {k + 4}) appears at {times[k]}, after {times[k - 1]}")
    if n and (times[0] < 0 or min(sizes) < 1):
        raise InputError("every time must be 0 or more and every size positive")
    return threshold, drain, times, sizes


def largest_first(threshold, drain, times, sizes, trace=None):
    """Simulate the time units, fixing the largest unfixed crack in each one.

    Returns ("SAFE", highest water) or ("FLOOD", time unit, water).

    Every unfixed crack grows by 1 per time unit, so at time t a crack that
    appeared at time a with size s has size s + (t - a) = (s - a) + t. The key
    s - a never changes, and the same t is added to every crack, so the largest
    crack is always the one with the largest key. The keys go into a heap once
    and are never updated: no crack has to be grown one by one.

    key_sum, the sum of the unfixed cracks' keys, gives the total size of the
    unfixed cracks at time t as key_sum + (number unfixed) * t in O(1).

    A time unit with no unfixed crack only drains water, so a run of them is
    skipped in one step. Every other time unit fixes a crack, so there are at
    most n of them, and the whole simulation takes O(n log n).

    trace, if a list, gets one line of text per time unit (for --trace).
    """
    heap = []            # -key of every unfixed crack: the largest key is on top
    key_sum = 0
    water = highest = 0
    n, k = len(times), 0
    t = 0
    while k < n or heap:
        if not heap and times[k] > t:      # nothing to fix until the next crack appears
            idle = times[k] - t
            water = max(0, water - drain * idle)
            if trace is not None:
                trace.append(f"Time {t}-{times[k] - 1}: no cracks to fix; "
                             f"the water drains to {water}")
            t = times[k]
        new = []
        while k < n and times[k] <= t:     # 1. the cracks of time unit t appear
            key = sizes[k] - times[k]
            heappush(heap, -key)
            key_sum += key
            new.append(sizes[k])
            k += 1
        key = -heappop(heap)               # 2. fix the largest crack
        key_sum -= key
        unfixed = key_sum + len(heap) * t  # 3. the water: add the unfixed sizes, drain
        before = water
        water = max(0, water + unfixed - drain)
        if water > highest:
            highest = water
        if trace is not None:
            appeared = ("" if not new else f"a crack of size {new[0]} appears; " if len(new) == 1
                        else f"cracks of size {', '.join(map(str, new))} appear; ")
            trace.append(f"Time {t}: {appeared}fix the size {key + t} crack; water = "
                         f"{before} + {unfixed} - {drain} = {water}"
                         + (" (stays 0)" if before + unfixed - drain < 0 else ""))
        if water >= threshold:
            return "FLOOD", t, water
        t += 1                             # 4. the unfixed cracks grow: t goes up by 1
    return "SAFE", highest


def main():
    threshold, drain, times, sizes = parse(read_input(sys.argv[1:], EXAMPLE))
    trace = [] if "--trace" in sys.argv[1:] else None
    result = largest_first(threshold, drain, times, sizes, trace)
    if trace is not None:
        print("\n".join(trace))
        print()
    print("\n".join(map(str, result)))


if __name__ == "__main__":
    run(main)
