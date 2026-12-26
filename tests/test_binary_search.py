import unittest
from itertools import combinations

from solutions.binary_search.p0704_binary_search import Solution


class TestBinarySearch(unittest.TestCase):
    def test_boundaries_and_absent_targets(self):
        cases = [
            ([8], 8, 0),
            ([8], 7, -1),
            ([-10, -2, 1, 6, 15], -10, 0),
            ([-10, -2, 1, 6, 15], 15, 4),
            ([-10, -2, 1, 6, 15], 1, 2),
            ([-10, -2, 1, 6, 15], -3, -1),
            ([-10, -2, 1, 6, 15], 16, -1),
            ([-10, -2, 1, 6, 15], -11, -1),
        ]
        for nums, target, expected in cases:
            with self.subTest(nums=nums, target=target):
                before = nums.copy()
                self.assertEqual(Solution().search(nums, target), expected)
                self.assertEqual(nums, before)

    def test_all_small_sorted_arrays_against_linear_search(self):
        for length in range(1, 8):
            for values in combinations(range(-3, 4), length):
                nums = list(values)
                for target in range(-4, 5):
                    expected = nums.index(target) if target in nums else -1
                    with self.subTest(nums=nums, target=target):
                        self.assertEqual(Solution().search(nums, target), expected)

    def test_maximum_length(self):
        nums = list(range(-9999, 10000, 2))
        self.assertEqual(len(nums), 10000)
        self.assertEqual(Solution().search(nums, -9999), 0)
        self.assertEqual(Solution().search(nums, 9999), 9999)
        self.assertEqual(Solution().search(nums, 0), -1)


if __name__ == "__main__":
    unittest.main()
