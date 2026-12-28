"""206. Reverse Linked List — Easy.

Problem: https://leetcode.com/problems/reverse-linked-list/
Intuition: split the list into a reversed prefix and an untouched suffix.
Move the first remaining node to the front of the reversed prefix, saving
its original successor before changing its link. When no nodes remain,
the reversed prefix is the entire list.

Time: O(n), where n is the number of nodes.
Auxiliary space: O(1), using only a fixed number of references.
"""
from typing import Optional


class ListNode:
    """Local node type for testing; LeetCode supplies its own ListNode."""

    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        previous = None
        current = head
        while current is not None:
            # Preserve the remaining list before reversing this link.
            following = current.next
            current.next = previous
            previous = current
            current = following

        return previous
