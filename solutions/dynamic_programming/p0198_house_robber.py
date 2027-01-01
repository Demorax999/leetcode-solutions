"""198. House Robber — Medium

Intuition:
Select the largest sum of non-adjacent values. At each position, either
skip the current value (keep the previous best) or include it (add it
to the best sum ending before the preceding position). These choices
cover every valid selection. Only the two preceding totals are needed.

Time: O(n), one pass over the values.
Space: O(1) auxiliary, two running totals.
"""
from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        two_back = one_back = 0
        for value in nums:
            # Including this value excludes its immediate predecessor.
            current = max(one_back, two_back + value)
            two_back, one_back = one_back, current
        return one_back
