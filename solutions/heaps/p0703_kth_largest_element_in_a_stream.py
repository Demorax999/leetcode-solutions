"""703. Kth Largest Element in a Stream — Easy

Intuition:
Keep only the k largest values seen so far in a min-heap. Its root is
the smallest of those retained values, hence the kth largest overall.
Once the heap is full, a new value can affect that rank only if it is
larger than the root. Equal values count separately in the ranking.

Time: O(n * log(k + 1)) initialization for n starting values;
      O(log(k + 1)) worst-case per add, O(1) when the value is discarded.
Space: O(k) auxiliary, independent of the stream length.
"""
import heapq
from typing import List


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self._k = k
        # Copy at most k values so the caller's list remains unchanged.
        self._heap = nums[:k]
        heapq.heapify(self._heap)
        for index in range(k, len(nums)):
            self.add(nums[index])

    def add(self, val: int) -> int:
        if len(self._heap) < self._k:
            heapq.heappush(self._heap, val)
        elif val > self._heap[0]:
            # Replace the smallest retained value with the new contender.
            heapq.heapreplace(self._heap, val)

        # The problem guarantees at least k values after the first add.
        return self._heap[0]
