"""704. Binary Search — Easy.

Problem: https://leetcode.com/problems/binary-search/
Intuition: in a sorted list, comparing the target with the middle element
lets us discard half of the remaining indices. The interval always contains
the target's index if it exists.

Time: O(log n). Auxiliary space: O(1).
"""
from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums) - 1

        while low <= high:
            mid = low + (high - low) // 2
            value = nums[mid]
            if value == target:
                return mid

            # Exclude mid itself: it has already been checked.
            if value < target:
                low = mid + 1
            else:
                high = mid - 1

        return -1
