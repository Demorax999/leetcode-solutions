"""78. Subsets — Medium

Intuition:
Each partial selection is already a valid subset. Starting from the empty
selection, extend it using only elements after the last chosen index.
This generates each subset once, without needing a set to deduplicate.

Time: O(n * 2**n), including the copies of the generated subsets.
Space: O(n) auxiliary for the recursion and current selection;
       O(n * 2**n) for the returned subsets.
"""
from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result: List[List[int]] = []
        path: List[int] = []

        def visit(start: int) -> None:
            # Save a snapshot, since backtracking will modify path.
            result.append(path.copy())

            for index in range(start, len(nums)):
                path.append(nums[index])
                visit(index + 1)
                path.pop()

        visit(0)
        return result
