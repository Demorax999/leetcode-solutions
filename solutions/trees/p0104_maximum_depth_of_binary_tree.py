"""104. Maximum Depth of Binary Tree — Easy.

Problem: https://leetcode.com/problems/maximum-depth-of-binary-tree/
Intuition: visit each node with the number of nodes on its path from the
root. Keep the largest depth seen. An explicit depth-first stack avoids
Python's recursion limit on a long, one-sided tree.

Time: O(n), where n is the number of nodes.
Auxiliary space: O(h), where h is the tree height (O(n) worst case).
"""
from typing import Optional


class TreeNode:
    """Local node type for testing; LeetCode provides its own TreeNode."""

    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        deepest = 0
        stack = [(root, 1)]
        while stack:
            node, depth = stack.pop()
            deepest = max(deepest, depth)

            # Every child is exactly one level below its parent.
            if node.right is not None:
                stack.append((node.right, depth + 1))
            if node.left is not None:
                stack.append((node.left, depth + 1))

        return deepest
