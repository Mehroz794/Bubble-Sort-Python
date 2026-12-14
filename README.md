# Bubble Sort in Python

A simple Python implementation of the Bubble Sort algorithm that generates random integers, sorts them in ascending order, and measures execution time using `time.perf_counter()`.

## How It Works
- Generates a list of random integers.
- Compares adjacent elements and swaps them if they are in the wrong order.
- Stops early if a full pass completes with zero swaps (meaning the list is already sorted).
- Prints the sorted list and total elapsed time in seconds.

## Complexity
- Best Case: O(n) (when the list is already sorted)
- Average Case: O(n^2)
- Worst Case: O(n^2)
- Space Complexity: O(1) (in-place sorting)

## How to Run
Make sure Python 3 is installed, then run:

python bubble_sort.py

## Notes
Bubble Sort is great for learning and small datasets, but for large lists (such as 100,000+ elements), faster algorithms like Merge Sort or Python's built-in `list.sort()` / `sorted()` (Timsort) are much better suited.
