import random
import time
import copy
import sys

sys.setrecursionlimit(100000)


def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]


def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]
        merge_sort(L)
        merge_sort(R)

        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1


def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        pivot_idx = partition(arr, low, high)
        quick_sort(arr, low, pivot_idx - 1)
        quick_sort(arr, pivot_idx + 1, high)


def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i = i + 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def generate_random(n):
    return [random.randint(1, 100000) for _ in range(n)]


def generate_sorted(n):
    return list(range(1, n + 1))


def generate_reverse_sorted(n):
    return list(range(n, 0, -1))


def generate_nearly_sorted(n, swap_percent=5):
    arr = list(range(1, n + 1))
    swaps_needed = int(n * (swap_percent / 100) / 2)
    if swaps_needed == 0 and n > 1: swaps_needed = 1
    for _ in range(swaps_needed):
        i, j = random.sample(range(n), 2)
        arr[i], arr[j] = arr[j], arr[i]
    return arr


def generate_flat(n, distinct_count=5):
    return [random.randint(1, distinct_count) for _ in range(n)]


def measure_time(sort_func, arr, iterations=1):
    total_time = 0
    for _ in range(iterations):
        arr_copy = copy.deepcopy(arr)
        start_time = time.time()
        sort_func(arr_copy)
        end_time = time.time()
        total_time += (end_time - start_time)
    return total_time / iterations


def run_experiment():
    algorithms = {"Bubble": bubble_sort, "Insertion": insertion_sort,
                  "Selection": selection_sort, "Merge": merge_sort, "Quick": quick_sort}
    sizes = [10, 100, 1000]

    print(f"{'Algorithm':<12} | {'Data types':<18} | {'Size':<8} | {'Time(sec)'}")
    print("-" * 55)

    for size in sizes:
        iterations = 1000 if size <= 100 else 1
        datasets = {
            "Random": generate_random(size),
            "Sorted": generate_sorted(size),
            "Reverse": generate_reverse_sorted(size),
            "Almost sorted": generate_nearly_sorted(size, 5),
            "Flat (repetitions)": generate_flat(size, 5)
        }

        for data_type, arr in datasets.items():
            for algo_name, sort_func in algorithms.items():
                try:
                    avg_time = measure_time(sort_func, arr, iterations)
                    print(f"{algo_name:<12} | {data_type:<18} | {size:<8} | {avg_time:.6f}")
                except RecursionError:
                    print(f"{algo_name:<12} | {data_type:<18} | {size:<8} | RECURRENCE ERROR!")
        print("-" * 55)


if __name__ == "__main__":
    run_experiment()