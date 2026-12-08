# LC 238. Product of Array Except Self
# https://leetcode.com/problems/product-of-array-except-self/

from typing import List


class Solution:
    # Pattern: Prefix & Suffix Pass (template 1) -- O(n) time / O(1) extra space
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n
        prefix = 1
        for i in range(n):  # res[i] = product of everything left of i
            res[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in range(n - 1, -1, -1):  # multiply in product of everything right of i
            res[i] *= suffix
            suffix *= nums[i]
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sol.productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert sol.productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    print("all tests passed")
