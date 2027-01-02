"""49. Group Anagrams — Medium

Intuition:
Anagrams contain the same number of each letter, regardless of order.
Count the 26 lowercase letters in every word, then use the immutable
count tuple as a dictionary key. Equal keys put words in the same group,
including duplicates and empty strings.

Time: O(n + L), where n is the number of words and L is their total
length. The fixed 26-letter alphabet makes key construction O(1) per word.
Space: O(n), including groups and their dictionary keys; the returned
groups store references to the original strings, not copies of their text.
"""
from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            counts = [0] * 26
            for letter in word:
                counts[ord(letter) - ord("a")] += 1
            # A tuple can be hashed; a list cannot.
            groups[tuple(counts)].append(word)
        return list(groups.values())
