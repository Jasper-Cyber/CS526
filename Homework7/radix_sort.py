"""Problem 2: least-significant-digit (LSD) radix sort, base 10.

Usage: python radix_sort.py radix/small.txt

Input:  one non-negative integer per line.
Output: the values in file order, then the values in increasing order.
"""
import sort_io

BASE = 10


def radix_sort(values):
    """Return a new list with the non-negative integers in increasing order.

    Sort by the ones digit, then by the tens digit, then the hundreds, and so
    on up to the largest value's highest digit. Each pass is a stable
    counting sort, so after the pass for one digit the values are in order by
    their last digits up to that one. Numbers with fewer digits simply have a
    digit of 0 in the higher places. With d digits in the largest value, the
    time is O(d * (n + BASE)).
    """
    if not values:
        return []
    largest = max(values)
    place = 1                    # 1, 10, 100, ...: the digit sorted by in this pass
    while largest // place > 0:
        values = counting_sort_by_digit(values, place)
        place *= BASE
    return values


def counting_sort_by_digit(values, place):
    """Return the values stably sorted by their digit at place (1 = ones, 10 = tens, ...).

    1. Count how many values have each digit 0..9.
    2. From the counts, work out where the first value with each digit goes:
       digit 0 values start at index 0, digit 1 values right after them, etc.
    3. Go through the values from left to right and put each one at the next
       free index for its digit. Values with the same digit are placed in
       the order they arrive, which is what makes the pass stable.
    """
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


if __name__ == "__main__":
    sort_io.run("Radix sort (LSD, base 10)", radix_sort, non_negative=True)
