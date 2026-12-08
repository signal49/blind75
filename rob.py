# LC 198. House Robber
# https://leetcode.com/problems/house-robber/

from typing import List


class Solution:
    # Pattern: 1-D DP with rolling variables (template 13, dp_1d_template)
    # O(n) time / O(1) space
    def rob(self, nums: List[int]) -> int:
        prev2 = prev1 = 0  # best up to house i-2, best up to house i-1
        for x in nums:
            curr = max(prev1, prev2 + x)  # skip this house, or rob it
            prev2, prev1 = prev1, curr
        return prev1


if __name__ == "__main__":
    sol = Solution()
    assert sol.rob([1, 2, 3, 1]) == 4
    assert sol.rob([2, 7, 9, 3, 1]) == 12
    assert sol.rob([2, 1, 1, 2]) == 4
    print("all tests passed")
