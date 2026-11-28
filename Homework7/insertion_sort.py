"""Problem 1: insertion sort.

Usage: python insertion_sort.py sorting/small.txt
"""
import sort_io


def insertion_sort(values):
    """Sort the list in place and return it.

    values[0..k-1] is always the sorted part. Each step takes the next value,
    values[k], and inserts it into the sorted part: larger values in the
    sorted part move one place to the right until the gap reaches the spot
    where the value belongs. Only values strictly larger than it move, so
    equal values keep their original order (insertion sort is stable).
    O(n^2) comparisons in the worst case (reversed input), O(n) when the
    input is already sorted, and no extra memory.
    """
    for k in range(1, len(values)):
        value = values[k]
        j = k - 1
        while j >= 0 and values[j] > value:
            values[j + 1] = values[j]       # move the larger value one place right
            j -= 1
        values[j + 1] = value               # the gap is where value belongs
    return values


if __name__ == "__main__":
    sort_io.run("Insertion sort", insertion_sort)
