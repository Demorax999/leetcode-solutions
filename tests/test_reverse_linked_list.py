import itertools
import unittest

from solutions.linked_lists.p0206_reverse_linked_list import ListNode, Solution


def build_list(values):
    nodes = [ListNode(value) for value in values]
    for left, right in zip(nodes, nodes[1:]):
        left.next = right
    return nodes


class TestReverseLinkedList(unittest.TestCase):
    def assert_chain(self, head, expected_nodes):
        # Bounded traversal detects incorrect links, repeated nodes and cycles.
        for expected in expected_nodes:
            self.assertIs(head, expected)
            head = head.next
        self.assertIsNone(head)

    def check_reversal(self, values):
        nodes = build_list(values)
        head = nodes[0] if nodes else None
        reversed_head = Solution().reverseList(head)
        self.assert_chain(reversed_head, reversed(nodes))
        self.assertEqual([node.val for node in nodes], list(values))
        return reversed_head, nodes

    def test_empty_single_pair_and_duplicates(self):
        for values in ([], [0], [1, 2], [2, -1, 2, 0, 2], [-5000, 5000]):
            with self.subTest(values=values):
                self.check_reversal(values)

    def test_all_short_lists(self):
        for size in range(7):
            for values in itertools.product((-1, 0, 1), repeat=size):
                self.check_reversal(values)

    def test_maximum_length(self):
        self.check_reversal(list(range(-2500, 2500)))

    def test_reversing_twice_restores_original_links(self):
        head, nodes = self.check_reversal([5, 1, 5, 7, 0])
        restored = Solution().reverseList(head)
        self.assert_chain(restored, nodes)


if __name__ == "__main__":
    unittest.main()
