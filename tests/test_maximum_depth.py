import unittest
from functools import lru_cache

from solutions.trees.p0104_maximum_depth_of_binary_tree import Solution, TreeNode


@lru_cache(maxsize=None)
def shapes(size):
    """Enumerate all ordered binary-tree shapes of a small size."""
    if size == 0:
        return (None,)
    return tuple(
        (left, right)
        for left_size in range(size)
        for left in shapes(left_size)
        for right in shapes(size - left_size - 1)
    )


def build(shape):
    if shape is None:
        return None
    left, right = shape
    return TreeNode(-3, build(left), build(right))


def reference_depth(shape):
    if shape is None:
        return 0
    return 1 + max(reference_depth(shape[0]), reference_depth(shape[1]))


class TestMaximumDepth(unittest.TestCase):
    def test_empty_single_and_uneven_tree(self):
        self.assertEqual(Solution().maxDepth(None), 0)
        self.assertEqual(Solution().maxDepth(TreeNode(-100)), 1)
        root = TreeNode(4, TreeNode(0), TreeNode(4, TreeNode(9, TreeNode(1))))
        self.assertEqual(Solution().maxDepth(root), 4)
        # Traversal must leave the tree unchanged.
        self.assertEqual(root.right.left.left.val, 1)
        self.assertIsNone(root.left.right)

    def test_all_small_tree_shapes(self):
        for size in range(8):
            for shape in shapes(size):
                with self.subTest(size=size, shape=shape):
                    self.assertEqual(
                        Solution().maxDepth(build(shape)), reference_depth(shape)
                    )

    def test_maximum_length_skewed_tree(self):
        root = TreeNode()
        for i in range(9999):
            root = TreeNode(i % 201 - 100, left=root) if i % 2 else TreeNode(
                i % 201 - 100, right=root
            )
        self.assertEqual(Solution().maxDepth(root), 10000)

    def test_large_balanced_tree(self):
        nodes = [TreeNode(i % 201 - 100) for i in range(8191)]
        for i in range(4095):
            nodes[i].left = nodes[2 * i + 1]
            nodes[i].right = nodes[2 * i + 2]
        self.assertEqual(Solution().maxDepth(nodes[0]), 13)


if __name__ == "__main__":
    unittest.main()
