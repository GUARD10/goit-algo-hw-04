from __future__ import annotations

import heapq
from typing import List, Sequence


def merge_k_lists(lists: Sequence[Sequence[int]]) -> List[int]:
    normalized = [sorted(lst) for lst in lists]
    heap: list[tuple[int, int, int]] = []
    result: List[int] = []

    for list_idx, lst in enumerate(normalized):
        if lst:
            heapq.heappush(heap, (lst[0], list_idx, 0))

    while heap:
        value, list_idx, elem_idx = heapq.heappop(heap)
        result.append(value)
        next_idx = elem_idx + 1
        if next_idx < len(normalized[list_idx]):
            next_value = normalized[list_idx][next_idx]
            heapq.heappush(heap, (next_value, list_idx, next_idx))

    return result


def main() -> None:
    demo_lists = [[7, 1, 4, 5], [1, 3, 4, 2], [2, 6, 2]]
    merged = merge_k_lists(demo_lists)
    print("Input:", demo_lists)
    print("Merged:", merged)


if __name__ == "__main__":
    main()
