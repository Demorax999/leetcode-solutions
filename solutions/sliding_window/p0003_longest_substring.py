"""3. Longest Substring Without Repeating Characters — Medium.

Intuition: keep a window with unique characters. Jump its left boundary
past a repeated character's last position, but never move it backward.
Time: O(n). Space: O(min(n, alphabet size)).
"""
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen: dict[str, int] = {}
        left = best = 0

        for right, char in enumerate(s):
            left = max(left, last_seen.get(char, -1) + 1)
            last_seen[char] = right
            best = max(best, right - left + 1)
        return best
