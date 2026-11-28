"""Problem 1: quick sort.

Usage: python quick_sort.py sorting/small.txt

Pivot rule: median of three (the median of the first, middle and last values
of the part being sorted). Partition: three-way, into values smaller than,
equal to, and larger than the pivot.
"""
import sort_io


def quick_sort(values):
    """Sort the list in place and return it."""
    sort_range(values, 0, len(values) - 1)
    return values


def sort_range(values, lo, hi):
    """Sort values[lo..hi] in place (both ends included).

    Partition the range around a pivot, then sort the "smaller" part and the
    "larger" part; the "equal" part is already in its final place. To keep
    the recursion shallow, the program recurses into the shorter part and
    loops on the longer one, so the recursion depth is at most about log2(n)
    even when the pivots are poor.
    """
    while lo < hi:
        pivot = median_of_three(values, lo, hi)
        lt, gt = partition(values, lo, hi, pivot)
        if lt - lo < hi - gt:
            sort_range(values, lo, lt - 1)      # shorter part: recursion
            lo = gt + 1                         # longer part: next loop pass
        else:
            sort_range(values, gt + 1, hi)
            hi = lt - 1


def median_of_three(values, lo, hi):
    """Return the median of the first, middle and last values of values[lo..hi].

    Picking the first or last value as the pivot makes already-sorted input
    the worst case, O(n^2). The median of three is close to the middle value
    for sorted, reversed and random input alike.
    """
    a, b, c = values[lo], values[(lo + hi) // 2], values[hi]
    if a <= b <= c or c <= b <= a:
        return b
    if b <= a <= c or c <= a <= b:
        return a
    return c


def partition(values, lo, hi, pivot):
    """Rearrange values[lo..hi] into  < pivot | == pivot | > pivot  and return (lt, gt).

    After the call, values[lt..gt] are the values equal to the pivot. While it
    runs, the range is split into four parts:

        values[lo .. lt-1]   < pivot
        values[lt .. i-1]    == pivot
        values[i  .. gt]     not looked at yet
        values[gt+1 .. hi]   > pivot

    Each step looks at values[i] and moves it into the right part, so the
    partition takes one pass, O(n). Putting all values equal to the pivot in
    the middle means a file full of repeated values cannot slow quick sort
    down: those values are finished after one pass.
    """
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


if __name__ == "__main__":
    sort_io.run("Quick sort (median-of-three pivot)", quick_sort)
