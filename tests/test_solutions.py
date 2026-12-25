import unittest
from itertools import product

from solutions.arrays.p0001_two_sum import Solution as TwoSum
from solutions.sliding_window.p0003_longest_substring import Solution as Substring
from solutions.intervals.p0056_merge_intervals import Solution as Intervals
from solutions.dynamic_programming.p0322_coin_change import Solution as Coins
from solutions.two_pointers.p0042_trapping_rain_water import Solution as Water


class TestSolutions(unittest.TestCase):
    def test_two_sum(self):
        for nums, target, expected in [
            ([2, 7, 11, 15], 9, [0, 1]),
            ([3, 3], 6, [0, 1]),
            ([-3, 4, 3, 90], 0, [0, 2]),
        ]:
            with self.subTest(nums=nums):
                self.assertEqual(sorted(TwoSum().twoSum(nums, target)), expected)

    def test_substring(self):
        for s, expected in [("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3),
                            ("", 0), ("abba", 2), ("dvdf", 3)]:
            with self.subTest(s=s):
                self.assertEqual(Substring().lengthOfLongestSubstring(s), expected)

    def test_substring_exhaustive(self):
        for length in range(7):
            for chars in product("abc", repeat=length):
                s = "".join(chars)
                expected = max((j - i for i in range(len(s)+1)
                                for j in range(i, len(s)+1)
                                if len(set(s[i:j])) == j-i), default=0)
                self.assertEqual(Substring().lengthOfLongestSubstring(s), expected)

    def test_merge(self):
        pairs = [[1, 3], [2, 6], [8, 10], [15, 18]]
        self.assertEqual(Intervals().merge(pairs), [[1, 6], [8, 10], [15, 18]])
        self.assertEqual(pairs, [[1, 3], [2, 6], [8, 10], [15, 18]])
        self.assertEqual(Intervals().merge([[4, 5], [1, 4]]), [[1, 5]])
        self.assertEqual(Intervals().merge([[1, 10], [2, 3]]), [[1, 10]])
        self.assertEqual(Intervals().merge([]), [])

    def test_coin_change(self):
        for coins, amount, expected in [([1, 2, 5], 11, 3), ([2], 3, -1),
                                         ([1], 0, 0), ([2, 5, 10, 1], 27, 4)]:
            with self.subTest(amount=amount):
                self.assertEqual(Coins().coinChange(coins, amount), expected)

    def test_trap(self):
        for heights, expected in [([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
                                   ([4, 2, 0, 3, 2, 5], 9), ([], 0),
                                   ([3, 2, 1], 0), ([2, 0, 2], 2)]:
            with self.subTest(heights=heights):
                self.assertEqual(Water().trap(heights), expected)

    def test_trap_exhaustive(self):
        for length in range(7):
            for values in product(range(4), repeat=length):
                expected = sum(min(max(values[:i+1]), max(values[i:])) - h
                               for i, h in enumerate(values))
                self.assertEqual(Water().trap(list(values)), expected)


if __name__ == "__main__":
    unittest.main()
