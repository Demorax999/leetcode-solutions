"""Check grouping against an independent sorted-letter reference."""
from collections import defaultdict
from itertools import product
import unittest

from solutions.arrays.p0049_group_anagrams import Solution


def normalize(groups):
    # Group order and the order of words inside each group are irrelevant.
    return sorted(tuple(sorted(group)) for group in groups)


def reference(words):
    groups = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)
    return normalize(groups.values())


class TestGroupAnagrams(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def check_words(self, words):
        snapshot = words.copy()
        self.assertEqual(normalize(self.solution.groupAnagrams(words)), reference(words))
        self.assertEqual(words, snapshot)

    def test_mixed_groups(self):
        self.check_words(["pots", "stop", "tops", "post", "spot", "opts", "dog", "god", "cat"])

    def test_empty_single_and_duplicate_words(self):
        for words in [[""], ["z"], ["", "", "a", "a", "aa", "aa"]]:
            with self.subTest(words=words):
                self.check_words(words)

    def test_different_counts_and_letter_positions(self):
        self.check_words(["aab", "aba", "abb", "bab", "az", "za", "aa", "zz"])

    def test_exhaustive_small_inputs(self):
        words = ("", "a", "b", "aa", "ab", "ba", "bb", "aab", "aba")
        for length in range(1, 5):
            for values in product(words, repeat=length):
                self.check_words(list(values))

    def test_maximum_word_length_and_count(self):
        words = ["a" * 99 + "z", "z" + "a" * 99, "b" * 100, ""] * 2500
        self.check_words(words)

    def test_repeated_calls_have_no_shared_state(self):
        self.check_words(["abc", "bca", "cba"])
        self.check_words(["abc", "xyz"])
