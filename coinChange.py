# LC 322. Coin Change
# https://leetcode.com/problems/coin-change/

from typing import List


class Solution:
    # Pattern: 1-D DP, unbounded knapsack (template 13)
    # O(A·C) time / O(A) space   (A = amount, C = number of coins)
    def coinChange(self, coins: List[int], amount: int) -> int:
        INF = amount + 1  # more coins than could ever be needed
        dp = [INF] * (amount + 1)  # dp[a] = fewest coins to make a
        dp[0] = 0
        for a in range(1, amount + 1):
            for coin in coins:
                if coin <= a:
                    dp[a] = min(dp[a], 1 + dp[a - coin])  # use one `coin`
        return dp[amount] if dp[amount] != INF else -1


if __name__ == "__main__":
    sol = Solution()
    assert sol.coinChange([1, 2, 5], 11) == 3
    assert sol.coinChange([2], 3) == -1
    assert sol.coinChange([1], 0) == 0
    assert sol.coinChange([186, 419, 83, 408], 6249) == 20
    print("all tests passed")
