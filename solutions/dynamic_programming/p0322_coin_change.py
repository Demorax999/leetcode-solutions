"""322. Coin Change — Medium.

Intuition: dp[x] is the fewest coins needed to make x. Try every coin
as the final coin and reuse the best result for the remaining amount.
Time: O(amount * number of coins). Space: O(amount).
"""
from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        unreachable = amount + 1
        dp = [0] + [unreachable] * amount

        for value in range(1, amount + 1):
            for coin in coins:
                if coin <= value:
                    dp[value] = min(dp[value], dp[value - coin] + 1)

        return -1 if dp[amount] == unreachable else dp[amount]
