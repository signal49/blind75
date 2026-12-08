# LC 268. Missing Number
# https://leetcode.com/problems/missing-number/

from typing import List


class Solution:
    # Pattern: Bit Manipulation, XOR cancellation (template 15) -- O(n) time / O(1) space
    def missingNumber(self, nums: List[int]) -> int:
        res = len(nums)  # include index n, which the loop below never reaches
        for i, x in enumerate(nums):
            res ^= i ^ x  # every value that's present cancels with its index
        return res

    # Alternative: Gauss sum
    def missingNumberSum(self, nums: List[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)


if __name__ == "__main__":
    sol = Solution()
    for f in (sol.missingNumber, sol.missingNumberSum):
        assert f([3, 0, 1]) == 2
        assert f([0, 1]) == 2
        assert f([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    print("all tests passed")
