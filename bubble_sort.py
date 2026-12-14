import random
import time


def bubble_sort(arr):
    n = len(arr)
    while True:
        swaps = 0
        j = 0
        while j < n - 1:
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
            j += 1
        if swaps == 0:
            break
    return arr


def main():
    numbers = [random.randint(0, 10_000_000) for _ in range(20)]
    print("Before:", numbers)

    start = time.perf_counter()
    bubble_sort(numbers)
    end = time.perf_counter()

    print("After: ", numbers)
    print(f"Elapsed time: {end - start:.6f} seconds")


if __name__ == "__main__":
    main()

