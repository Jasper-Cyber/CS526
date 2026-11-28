"""Problem 1: merge sort.

Usage: python merge_sort.py sorting/small.txt

Input:  one integer per line (negative values and repeats are allowed).
Output: the values in file order, then the values in increasing order.
"""
import sort_io


def merge_sort(values):
    """Return a new list with the values in increasing order.

    Divide: split the list into two halves. Conquer: sort each half with merge
    sort. Combine: merge the two sorted halves. A list of 0 or 1 values is
    already sorted, which ends the recursion. The list is halved log n times
    and each level of halving does O(n) merging work, so the total is
    O(n log n) in every case. Extra memory: O(n) for the merged lists.
    """
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    return merge(left, right)


def merge(left, right):
    """Merge two sorted lists into one sorted list.

    i and j point at the smallest value not yet used in each list. Each step
    takes the smaller of left[i] and right[j]. On a tie it takes left[i], so
    equal values keep their original order (merge sort is stable). When one
    list runs out, the rest of the other list is already sorted and is added
    as it is.
    """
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


if __name__ == "__main__":
    sort_io.run("Merge sort", merge_sort)
