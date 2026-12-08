# LC 153. Find Minimum in Rotated Sorted Array
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

from typing import List


class Solution:
    # Pattern: Binary Search, rotated (template 5) -- O(log n) time / O(1) space
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:  # converge to a single index
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1  # rotation point (min) is strictly right of mid
            else:
                right = mid  # mid..right is sorted, so min is at mid or left of it
        return nums[left]


if __name__ == "__main__":
    sol = Solution()
    assert sol.findMin([3, 4, 5, 1, 2]) == 1
    assert sol.findMin([4, 5, 6, 7, 0, 1, 2]) == 0
    assert sol.findMin([11, 13, 15, 17]) == 11
    assert sol.findMin([2, 1]) == 1
    print("all tests passed")
