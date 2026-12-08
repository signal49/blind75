# LC 53. Maximum Subarray
# https://leetcode.com/problems/maximum-subarray/

from typing import List


class Solution:
    # Pattern: Greedy / Kadane's algorithm -- O(n) time / O(1) space
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = nums[0]
        curr_sum = 0
        for x in nums:
            if curr_sum < 0:  # a negative prefix only hurts: drop it
                curr_sum = 0
            curr_sum += x
            max_sum = max(max_sum, curr_sum)
        return max_sum


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert sol.maxSubArray([1]) == 1
    assert sol.maxSubArray([5, 4, -1, 7, 8]) == 23
    assert sol.maxSubArray([-3, -1, -2]) == -1
    print("all tests passed")
