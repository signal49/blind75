# LC 213. House Robber II
# https://leetcode.com/problems/house-robber-ii/

from typing import List


class Solution:
    # Pattern: 1-D DP (template 13) run twice -- O(n) time / O(1) space
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        # Circle: first and last are neighbors, so exclude one or the other.
        return max(self.rob_linear(nums[:-1]), self.rob_linear(nums[1:]))

    def rob_linear(self, nums: List[int]) -> int:  # LC 198
        prev2 = prev1 = 0
        for x in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1


if __name__ == "__main__":
    sol = Solution()
    assert sol.rob([2, 3, 2]) == 3
    assert sol.rob([1, 2, 3, 1]) == 4
    assert sol.rob([1, 2, 3]) == 3
    assert sol.rob([5]) == 5
    print("all tests passed")
