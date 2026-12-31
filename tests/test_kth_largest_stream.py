"""Compare streaming ranks to an independent sorting baseline."""
from itertools import product
import unittest

from solutions.heaps.p0703_kth_largest_element_in_a_stream import KthLargest


class TestKthLargestStream(unittest.TestCase):
    def assert_ranks(self, k, nums, additions):
        original = list(nums)
        seen = original.copy()
        stream = KthLargest(k, nums)
        for val in additions:
            seen.append(val)
            self.assertEqual(stream.add(val), sorted(seen, reverse=True)[k - 1])
            self.assertEqual(len(stream._heap), min(k, len(seen)))
        self.assertEqual(nums, original)

    def test_single_rank_and_empty_start(self):
        self.assert_ranks(1, [], [-10000, -10, -20, 0, 10000, 10000])
        self.assert_ranks(3, [0, -1], [-2, 3, 5, 1])
        self.assert_ranks(2, [10000, -10000], [-10000, 10000, 0])

    def test_duplicates_and_mixed_values(self):
        self.assert_ranks(3, [5, 1, 9, 3], [2, 7, 10, 4, 9])
        self.assert_ranks(4, [2, 2, 2, 2, 3], [2, 4, 5, 3])
        self.assert_ranks(3, [-5, -4, -3, -2], [-10, -4, -1, -1])

    def test_every_short_stream(self):
        for n in range(5):
            for initial in product((-1, 0, 1), repeat=n):
                for k in range(1, n + 2):
                    for additions in product((-1, 0, 1), repeat=3):
                        self.assert_ranks(k, list(initial), additions)

    def test_maximum_initial_length_and_updates(self):
        nums = list(range(10000))
        stream = KthLargest(10000, nums)
        for expected in range(1, 10001):
            self.assertEqual(stream.add(10000), expected)
            self.assertEqual(len(stream._heap), 10000)
        self.assertEqual(nums, list(range(10000)))

    def test_separate_instances(self):
        first = KthLargest(1, [0])
        second = KthLargest(2, [10, 20])
        self.assertEqual(first.add(100), 100)
        self.assertEqual(second.add(15), 15)
        self.assertEqual(first.add(-10), 100)
