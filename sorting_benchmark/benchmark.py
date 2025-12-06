from __future__ import annotations

import random
import timeit
from typing import Callable, Iterable, List, Sequence, Any


def insertion_sort(arr: Sequence[int]) -> List[int]:
    a = list(arr)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(arr: Sequence[int]) -> List[int]:
    if len(arr) <= 1:
        return list(arr)
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left: Sequence[int], right: Sequence[int]) -> List[int]:
    merged: List[int] = []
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


def quick_sort(arr: Sequence[int]) -> List[int]:
    if len(arr) <= 1:
        return list(arr)
    pivot = arr[len(arr) // 2]
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


def run_and_time(fn: Callable[[Sequence[int]], List[int]], data: Sequence[int], repeat: int = 3) -> float:
    timer = timeit.Timer(lambda: fn(data))
    return min(timer.repeat(repeat=repeat, number=1))


def run_benchmarks(
    sizes: Iterable[int] = (10_000, 50_000, 100_000),
    repeat: int = 3,
    seed: int | None = 42,
) -> List[dict]:
    rng = random.Random(seed)
    algorithms: list[tuple[str, Callable[[Sequence[int]], List[int]]]] = [
        ("insertion_sort", insertion_sort),
        ("merge_sort", merge_sort),
        ("quick_sort", quick_sort),
        ("timsort (sorted)", sorted),
    ]

    results: List[dict] = []
    for n in sizes:
        data = [rng.randint(-100, 100) for _ in range(n)]
        row: dict[str, int | str | float] = {"size": n}
        for name, func in algorithms:
            if name == "insertion_sort" and n > 20_000:
                row[name] = "more than 1s"
                continue
            row[name] = run_and_time(func, data, repeat=repeat)
        results.append(row)
    return results


def _format_results(results: List[dict]) -> str:
    lines = []
    header = f"{'N':>10} | {'insertion':>12} | {'merge':>10} | {'quick':>10} | {'timsort':>10}"
    lines.append(header)
    lines.append("-" * len(header))
    for row in results:
        def fmt(v) -> str:
            if isinstance(v, (int, float)):
                return f"{v:0.4f}s"
            if v is None:
                return "skip"
            return str(v)

        lines.append(
            f"{row['size']:>10} | "
            f"{fmt(row.get('insertion_sort')):>12} | "
            f"{fmt(row.get('merge_sort')):>10} | "
            f"{fmt(row.get('quick_sort')):>10} | "
            f"{fmt(row.get('timsort (sorted)')):>10}"
        )
    return "\n".join(lines)


def _print_samples(data: Sequence[int]) -> None:
    algorithms: list[tuple[str, Callable[[Sequence[int]], List[int]]]] = [
        ("insertion_sort", insertion_sort),
        ("merge_sort", merge_sort),
        ("quick_sort", quick_sort),
        ("timsort (sorted)", sorted),
    ]
    print("Sample data:", list(data))
    for name, func in algorithms:
        sorted_data = func(data)
        print(f"{name} ->", sorted_data)


def main() -> None:
    demo_rng = random.Random(7)
    sample = [demo_rng.randint(-10, 10) for _ in range(12)]
    _print_samples(sample)
    results = run_benchmarks()
    print(_format_results(results))


if __name__ == "__main__":
    main()
