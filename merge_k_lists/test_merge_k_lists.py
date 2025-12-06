import unittest

from merge_k_lists.merge_k_lists import merge_k_lists


class TestMergeKLists(unittest.TestCase):
    def test_example_from_prompt(self):
        lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
        self.assertEqual([1, 1, 2, 3, 4, 4, 5, 6], merge_k_lists(lists))

    def test_handles_empty_lists(self):
        lists = [[], [2, 3], [], [1]]
        self.assertEqual([1, 2, 3], merge_k_lists(lists))

    def test_all_empty(self):
        self.assertEqual([], merge_k_lists([[], [], []]))

    def test_duplicates_and_negatives(self):
        lists = [[-3, -1, 0], [-2, -1, 2], [-3, 5]]
        self.assertEqual([-3, -3, -2, -1, -1, 0, 2, 5], merge_k_lists(lists))

    def test_unsorted_input_is_normalized(self):
        lists = [[1, 4, 5], [1, 3, 4], [2, 6, 2]]
        self.assertEqual([1, 1, 2, 2, 3, 4, 4, 5, 6], merge_k_lists(lists))


if __name__ == "__main__":
    unittest.main()
