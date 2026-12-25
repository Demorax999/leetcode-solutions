"""20. Valid Parentheses — Easy.

Intuition: store the unmatched opening brackets in a stack. Every closing
bracket must match the latest opening bracket; at the end the stack must be empty.
Time: O(n). Auxiliary space: O(n).
"""


class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack: list[str] = []

        for char in s:
            if char in pairs:
                if not stack or stack.pop() != pairs[char]:
                    return False
            else:
                stack.append(char)

        return not stack
