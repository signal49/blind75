# LC 152. Maximum Product Subarray
# https://leetcode.com/problems/maximum-product-subarray/

from typing import List


class Solution:
    # Pattern: 1-D DP tracking max AND min (Kadane's variant) -- O(n) time / O(1) space
    def maxProduct(self, nums: List[int]) -> int:
        best = curr_max = curr_min = nums[0]
        for x in nums[1:]:
            # a negative x turns the smallest product into the largest, so keep both
            candidates = (x, x * curr_max, x * curr_min)
            curr_max, curr_min = max(candidates), min(candidates)
            best = max(best, curr_max)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxProduct([2, 3, -2, 4]) == 6
    assert sol.maxProduct([-2, 0, -1]) == 0
    assert sol.maxProduct([-2, 3, -4]) == 24
    assert sol.maxProduct([-2]) == -2
    print("all tests passed")
