"""56. Merge Intervals — Medium.

Intuition: sort by start time. Only the most recent merged interval can
overlap the next one; extend it or add a new interval accordingly.
Time: O(n log n). Space: O(n), including sorted copy and output.
"""
from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        merged: List[List[int]] = []
        for start, end in sorted(intervals):
            if merged and start <= merged[-1][1]:
                # Touching endpoints count as overlapping.
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged
