Українською | [English](#english)

# Домашнє завдання 4: Алгоритми сортування

## Структура
- `sorting_benchmark/benchmark.py` — insertion/merge/quick sort, запуск бенчмарків через `main`.
- `sorting_benchmark/test_benchmark.py` — тести коректності та хелперів.
- `merge_k_lists/merge_k_lists.py` — опціональна функція `merge_k_lists` (k-way merge через heap).
- `merge_k_lists/test_merge_k_lists.py` — тести до опціонального завдання.

## Як запускати
- Бенчмарки: `python -m sorting_benchmark.benchmark`
- Налаштування в коді: `run_benchmarks(sizes=(...), repeat=..., seed=...)`
- Тести: `python -m unittest discover`

## Приклад результатів (repeat=1, seed=123)
| N      | Вставками       | Злиттям  | Швидке  | Timsort |
|--------|-----------------|----------|---------|---------|
| 10 000 | 0.9484 c        | 0.0097 c | 0.0085 c| 0.0007 c |
| 50 000 | more than 1s    | 0.0550 c | 0.0491 c| 0.0044 c |
| 100 000| more than 1s    | 0.1177 c | 0.0983 c| 0.0092 c |

## Висновки
- Insertion sort має O(n²) і різко сповільнюється зі зростанням `N`.
- Merge sort і quick sort дають O(n log n); quick sort у цій версії не стабільний.
- Вбудований `sorted` (Timsort) найшвидший у замірах та є стабільним, тому рекомендований до використання.
- `merge_k_lists` виконує об’єднання за O(M log k), де `M` — сумарна довжина списків.

---

# English

[Українською](#домашнє-завдання-4-алгоритми-сортування) | English

## Structure
- `sorting_benchmark/benchmark.py` — insertion/merge/quick sort plus benchmark entrypoint.
- `sorting_benchmark/test_benchmark.py` — tests for correctness and helpers.
- `merge_k_lists/merge_k_lists.py` — optional `merge_k_lists` (k-way merge via heap).
- `merge_k_lists/test_merge_k_lists.py` — tests for the optional task.

## How to run
- Benchmarks: `python -m sorting_benchmark.benchmark`
- Tunables in code: `run_benchmarks(sizes=(...), repeat=..., seed=...)`
- Tests: `python -m unittest discover`

## Sample results (repeat=1, seed=123)
| N       | insertion     | merge   | quick   | timsort |
|---------|---------------|---------|---------|---------|
| 10,000  | 0.9484 s      | 0.0097 s| 0.0085 s| 0.0007 s |
| 50,000  | more than 1s  | 0.0550 s| 0.0491 s| 0.0044 s |
| 100,000 | more than 1s  | 0.1177 s| 0.0983 s| 0.0092 s |

## Takeaways
- Insertion sort is O(n²) and slows sharply as `N` grows.
- Merge sort and quick sort are O(n log n); this quick sort implementation is not stable.
- Built-in `sorted` (Timsort) is fastest in measurements and stable, so it is the recommended default.
- `merge_k_lists` merges in O(M log k), where `M` is the total length of lists.
