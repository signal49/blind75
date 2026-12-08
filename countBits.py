# LC 338. Counting Bits
# https://leetcode.com/problems/counting-bits/

from typing import List


class Solution:
    # Pattern: Bit Manipulation + DP -- O(n) time / O(n) space
    def countBits(self, n: int) -> List[int]:
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            # i >> 1 drops the last bit (already computed); add it back if it was 1
            dp[i] = dp[i >> 1] + (i & 1)
        return dp


if __name__ == "__main__":
    sol = Solution()
    assert sol.countBits(2) == [0, 1, 1]
    assert sol.countBits(5) == [0, 1, 1, 2, 1, 2]
    assert sol.countBits(0) == [0]
    print("all tests passed")
