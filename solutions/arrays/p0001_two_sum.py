"""1. Two Sum — Easy.

Intuition: remember each previous value's index. For each new number, look up
the complement before inserting it, so we never reuse the same index.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen: dict[int, int] = {}
        for i, value in enumerate(nums):
            complement = target - value
            if complement in seen:
                return [seen[complement], i]
            seen[value] = i
        return []  # LeetCode guarantees exactly one valid pair.
