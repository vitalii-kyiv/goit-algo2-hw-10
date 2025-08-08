import random
import time
import math
from typing import List, Callable, Tuple
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt



def _partition(arr: List[int], lo: int, hi: int) -> int:
    """Lomuto partition scheme with pivot at arr[hi]."""
    pivot = arr[hi]
    i = lo - 1
    for j in range(lo, hi):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
    return i + 1

def deterministic_quick_sort(arr: List[int], pivot_rule: str = "last") -> List[int]:
    a = arr[:]  
    n = len(a)
    if n <= 1:
        return a
    
    stack: List[Tuple[int, int]] = [(0, n - 1)]
    while stack:
        lo, hi = stack.pop()
        while lo < hi:
            if pivot_rule == "first":
                a[lo], a[hi] = a[hi], a[lo]
            elif pivot_rule == "middle":
                mid = lo + (hi - lo) // 2
                a[mid], a[hi] = a[hi], a[mid]
            else:  
                pass  

            p = _partition(a, lo, hi)

            left_size = p - 1 - lo
            right_size = hi - (p + 1)
            if left_size < right_size:
                if p + 1 < hi:
                    stack.append((p + 1, hi))
                hi = p - 1
            else:
                if lo < p - 1:
                    stack.append((lo, p - 1))
                lo = p + 1
    return a

def randomized_quick_sort(arr: List[int]) -> List[int]:
    """
    Randomized QuickSort using an explicit stack.
    Returns a new sorted list.
    """
    a = arr[:]  
    n = len(a)
    if n <= 1:
        return a

    rnd = random.Random(42)  
    stack: List[Tuple[int, int]] = [(0, n - 1)]
    while stack:
        lo, hi = stack.pop()
        while lo < hi:
            p_idx = rnd.randint(lo, hi)
            a[p_idx], a[hi] = a[hi], a[p_idx]

            p = _partition(a, lo, hi)

            left_size = p - 1 - lo
            right_size = hi - (p + 1)
            if left_size < right_size:
                if p + 1 < hi:
                    stack.append((p + 1, hi))
                hi = p - 1
            else:
                if lo < p - 1:
                    stack.append((lo, p - 1))
                lo = p + 1
    return a


def run_benchmark(
    sizes=(10_000, 50_000, 100_000),
    repeats=5,
    value_range=(-10**9, 10**9),
    pivot_rule="last",
    seed=123
) -> pd.DataFrame:
    """
    Benchmarks both algorithms on random integer arrays.
    Returns a DataFrame with average times (seconds).
    """
    rng = random.Random(seed)
    results = []

    for n in sizes:
        
        base = [rng.randint(value_range[0], value_range[1]) for _ in range(n)]
        gt_sorted_prefix = sorted(base[:1000])
        gt_sorted_suffix = sorted(base[-1000:])

        
        times = []
        for _ in range(repeats):
            arr_copy = base[:]  
            t0 = time.perf_counter()
            out = randomized_quick_sort(arr_copy)
            t1 = time.perf_counter()
            assert out[:1000] == sorted(arr_copy)[:1000]
            assert out[-1000:] == sorted(arr_copy)[-1000:]
            times.append(t1 - t0)
        avg_rand = sum(times) / repeats

        times = []
        for _ in range(repeats):
            arr_copy = base[:]
            t0 = time.perf_counter()
            out = deterministic_quick_sort(arr_copy, pivot_rule=pivot_rule)
            t1 = time.perf_counter()
            assert out[:1000] == sorted(arr_copy)[:1000]
            assert out[-1000:] == sorted(arr_copy)[-1000:]
            times.append(t1 - t0)
        avg_det = sum(times) / repeats

        results.append({"Array Size": n,
                        "Randomized QuickSort (s)": round(avg_rand, 5),
                        "Deterministic QuickSort (s)": round(avg_det, 5),
                        "Deterministic Pivot": pivot_rule})
        print(f"Розмір масиву: {n}")
        print(f"   Рандомізований QuickSort: {avg_rand:.4f} секунд")
        print(f"   Детермінований QuickSort ({pivot_rule}): {avg_det:.4f} секунд\n")

    df = pd.DataFrame(results)
    return df

include_large = False  

sizes = (10_000, 50_000, 100_000, 500_000) if include_large else (10_000, 50_000, 100_000)
df = run_benchmark(sizes=sizes, repeats=5, pivot_rule="last")

csv_path = "quick_sort\quicksort_benchmark_results.csv"
df.to_csv(csv_path, index=False)

print("Результати бенчмарку QuickSort:")
print(df.to_string(index=False))



plt.figure(figsize=(8, 5))
plt.plot(df["Array Size"], df["Randomized QuickSort (s)"], marker="o", label="Randomized QuickSort")
plt.plot(df["Array Size"], df["Deterministic QuickSort (s)"], marker="o", label="Deterministic QuickSort")
plt.xlabel("Розмір масиву, елементів")
plt.ylabel("Середній час, секунд")
plt.title("Randomized vs Deterministic QuickSort: продуктивність")
plt.legend()
png_path = "quick_sort\quicksort_benchmark_plot.png"
plt.tight_layout()
plt.savefig(png_path)
plt.show()

csv_path, png_path
