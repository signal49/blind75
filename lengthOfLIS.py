# LC 300. Longest Increasing Subsequence
# https://leetcode.com/problems/longest-increasing-subsequence/

from bisect import bisect_left
from typing import List


class Solution:
    # Pattern: Patience sorting + binary search -- O(n log n) time / O(n) space
    def lengthOfLIS(self, nums: List[int]) -> int:
        # tails[k] = smallest possible tail of an increasing subsequence of length k+1
        tails = []
        for x in nums:
            i = bisect_left(tails, x)
            if i == len(tails):
                tails.append(x)  # x extends the longest subsequence
            else:
                tails[i] = x  # x is a smaller tail for length i+1
        return len(tails)

    # O(n^2) DP version -- easier to derive in an interview, mention it first
    def lengthOfLIS_dp(self, nums: List[int]) -> int:
        dp = [1] * len(nums)  # dp[i] = LIS ending at i
        for i in range(len(nums)):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], 1 + dp[j])
        return max(dp)


if __name__ == "__main__":
    sol = Solution()
    for f in (sol.lengthOfLIS, sol.lengthOfLIS_dp):
        assert f([10, 9, 2, 5, 3, 7, 101, 18]) == 4
        assert f([0, 1, 0, 3, 2, 3]) == 4
        assert f([7, 7, 7, 7, 7, 7, 7]) == 1
    print("all tests passed")
