import random
import unittest

from sorting_benchmark.benchmark import (
    insertion_sort,
    merge_sort,
    quick_sort,
    run_and_time,
    run_benchmarks,
)


class TestSortingAlgorithms(unittest.TestCase):
    def test_basic_cases(self):
        cases = [
            [],
            [1],
            [2, 1],
            [3, 2, 1],
            [1, 2, 3, 2, 1],
            [5, -1, 3, -1, 2],
        ]
        for arr in cases:
            expected = sorted(arr)
            self.assertEqual(expected, insertion_sort(arr))
            self.assertEqual(expected, merge_sort(arr))
            self.assertEqual(expected, quick_sort(arr))

    def test_random_consistency(self):
        rng = random.Random(0)
        arr = [rng.randint(-50, 50) for _ in range(200)]
        expected = sorted(arr)
        self.assertEqual(expected, insertion_sort(arr))
        self.assertEqual(expected, merge_sort(arr))
        self.assertEqual(expected, quick_sort(arr))


class TestBenchmarkHelpers(unittest.TestCase):
    def test_run_and_time_returns_float(self):
        arr = [3, 1, 2]
        t = run_and_time(sorted, arr, repeat=1)
        self.assertIsInstance(t, float)
        self.assertGreaterEqual(t, 0.0)

    def test_run_benchmarks_structure(self):
        results = run_benchmarks(sizes=(50, 200), repeat=1, seed=1)
        self.assertEqual(len(results), 2)
        for row in results:
            self.assertIn("size", row)
            self.assertIn("merge_sort", row)
            self.assertIn("quick_sort", row)
            self.assertIn("timsort (sorted)", row)
            self.assertIn("insertion_sort", row)
            self.assertIsInstance(row["merge_sort"], float)
            self.assertIsInstance(row["quick_sort"], float)
            self.assertIsInstance(row["timsort (sorted)"], float)
            self.assertIsInstance(row["insertion_sort"], float)


if __name__ == "__main__":
    unittest.main()
