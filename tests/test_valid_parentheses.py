import unittest
from solutions.stacks.p0020_valid_parentheses import Solution


class TestValidParentheses(unittest.TestCase):
    def test_examples_and_edges(self):
        examples = [
            ("()", True), ("()[]{}", True), ("(]", False),
            ("([)]", False), ("{[]}", True), ("]", False),
            ("(", False), ("", True), ("({[()]})", True),
        ]
        for s, expected in examples:
            with self.subTest(s=s):
                self.assertEqual(Solution().isValid(s), expected)
