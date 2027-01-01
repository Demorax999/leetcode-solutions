"""Cross-check the rolling dynamic program against explicit subsets."""
from itertools import product
import unittest

from solutions.dynamic_programming.p0198_house_robber import Solution


def brute_force(nums):
    best = 0
    for mask in range(1 << len(nums)):
        if mask & (mask << 1):
            continue  # Adjacent selections are invalid.
        total = sum(value for i, value in enumerate(nums) if mask & (1 << i))
        best = max(best, total)
    return best


class TestHouseRobber(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_single_and_two_values(self):
        for nums, expected in [([0], 0), ([400], 400), ([5, 9], 9), ([9, 5], 9)]:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.rob(nums), expected)

    def test_local_greedy_choice_is_not_always_best(self):
        self.assertEqual(self.solution.rob([5, 7, 5]), 10)
        self.assertEqual(self.solution.rob([2, 1, 1, 2]), 4)
        self.assertEqual(self.solution.rob([3, 8, 4, 9, 6]), 17)

    def test_all_short_arrays(self):
        for length in range(1, 8):
            for values in product((0, 1, 4), repeat=length):
                self.assertEqual(self.solution.rob(list(values)), brute_force(values), values)

    def test_maximum_length_and_value(self):
        self.assertEqual(self.solution.rob([400] * 100), 20000)
        self.assertEqual(self.solution.rob([0] * 100), 0)
        self.assertEqual(self.solution.rob([0, 400] * 50), 20000)

    def test_input_preserved_and_repeated_calls(self):
        nums = [10, 0, 2, 11, 0, 3]
        snapshot = nums.copy()
        self.assertEqual(self.solution.rob(nums), brute_force(nums))
        self.assertEqual(nums, snapshot)
        self.assertEqual(self.solution.rob([1]), 1)
