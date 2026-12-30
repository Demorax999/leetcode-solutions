"""Verify the power set, uniqueness, snapshots, and input preservation."""
from itertools import combinations, permutations
import unittest

from solutions.backtracking.p0078_subsets import Solution


class TestSubsets(unittest.TestCase):
    def assert_power_set(self, nums):
        before = nums.copy()
        result = Solution().subsets(nums)
        actual = {frozenset(subset) for subset in result}
        expected = {
            frozenset(combo)
            for size in range(len(nums) + 1)
            for combo in combinations(nums, size)
        }
        self.assertEqual(actual, expected)
        self.assertEqual(len(result), 2 ** len(nums))
        self.assertTrue(all(len(subset) == len(set(subset)) for subset in result))
        self.assertEqual(nums, before)
        self.assertEqual(len({id(subset) for subset in result}), len(result))

    def test_examples_and_edges(self):
        for nums in ([1, 2, 3], [0], [-10, 10], [4, -2, 0, 1]):
            with self.subTest(nums=nums):
                self.assert_power_set(nums)

    def test_all_short_distinct_orderings(self):
        # Includes every nonempty ordering of up to five distinct values.
        pool = [-2, -1, 0, 1, 2]
        for size in range(1, len(pool) + 1):
            for selection in permutations(pool, size):
                self.assert_power_set(list(selection))

    def test_maximum_length(self):
        self.assert_power_set(list(range(-5, 5)))

    def test_results_are_independent(self):
        solver = Solution()
        first = solver.subsets([1, 2])
        second = solver.subsets([3])
        first[0].append(99)
        self.assertNotIn(99, [value for subset in first[1:] for value in subset])
        self.assertEqual({frozenset(s) for s in second}, {frozenset(), frozenset({3})})
