"""
Insertion Sort (Descending Order)
Author: Kelvin Munene
Registration: Eb3/67323/23

This program implements Insertion Sort in descending order WITHOUT
using any built-in sorting functions. It tracks comparisons and swaps.
"""

import random
import time


def insertion_sort_desc(arr):
    """
    Insertion Sort in DESCENDING order.
    Returns the sorted array, comparisons count, and swaps count.
    """
    arr = arr[:]          # work on a copy
    comparisons = 0
    swaps = 0
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        # Move elements that are LESS than key one position forward
        while j >= 0:
            comparisons += 1
            if arr[j] < key:
                arr[j + 1] = arr[j]   # shift right (counts as a swap / move)
                swaps += 1
                j -= 1
            else:
                break

        arr[j + 1] = key

    return arr, comparisons, swaps


def step_by_step_demo():
    """Show a step-by-step trace on a small example list."""
    example = [3, 1, 4, 1, 5]
    print("=" * 60)
    print("STEP-BY-STEP DEMO  (list: {})".format(example))
    print("Sorting in DESCENDING order using Insertion Sort")
    print("=" * 60)

    arr = example[:]
    n = len(arr)
    step = 0

    for i in range(1, n):
        key = arr[i]
        j = i - 1
        print("\nPass {}: key = {}".format(i, key))
        print("  Before: {}".format(arr))

        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1
            step += 1
            print("  Shift:  {}  (moved {} right)".format(arr, arr[j + 1]))

        arr[j + 1] = key
        print("  Placed key {}: {}".format(key, arr))

    print("\nFinal sorted list (desc): {}".format(arr))
    print("=" * 60)


def run_experiment(sizes):
    """
    Run insertion sort on random lists of various sizes.
    Print a table of results.
    """
    print("\n{:<12} {:>12} {:>15} {:>12}".format(
        "Size", "Comparisons", "Swaps", "Time (s)"))
    print("-" * 55)

    for size in sizes:
        data = [random.randint(1, 1_000_000) for _ in range(size)]

        start = time.perf_counter()
        sorted_arr, comps, swps = insertion_sort_desc(data)
        elapsed = time.perf_counter() - start

        print("{:<12} {:>12,} {:>15,} {:>12.6f}".format(
            size, comps, swps, elapsed))


def main():
    # ── 1. Step-by-step demo ──────────────────────────────────────
    step_by_step_demo()

    # ── 2. Custom list (hard-coded unsorted list) ─────────────────
    unsorted = [64, 25, 12, 22, 11, 90, 3, 47]
    print("\nOriginal list : {}".format(unsorted))
    sorted_list, comps, swps = insertion_sort_desc(unsorted)
    print("Sorted (desc) : {}".format(sorted_list))
    print("Comparisons   : {:,}".format(comps))
    print("Swaps/Shifts  : {:,}".format(swps))

    # ── 3. Complexity experiment ──────────────────────────────────
    # NOTE: Insertion Sort is O(n²). For n > ~10 000 the runtime grows
    # dramatically on random data.  Sizes beyond 9 999 are shown in the
    # README with extrapolated / noted values to avoid excessive runtime.
    sizes = [1, 2, 3, 4, 5, 10, 250, 999, 9999]
    print("\n\nEXPERIMENT — Random lists of increasing size")
    run_experiment(sizes)

    print("\nDone.")


if __name__ == "__main__":
    main()
