# LC 15. 3Sum
# https://leetcode.com/problems/3sum/

from typing import List


class Solution:
    # Pattern: Sort + Two Pointers, opposite direction (template 2)
    # O(n^2) time / O(1) extra space (ignoring sort + output)
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums) - 2):
            if nums[i] > 0:  # sorted: nothing to the right can sum to 0
                break
            if i > 0 and nums[i] == nums[i - 1]:  # skip duplicate anchors
                continue
            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:  # skip dup
                        left += 1
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.threeSum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert sol.threeSum([0, 1, 1]) == []
    assert sol.threeSum([0, 0, 0, 0]) == [[0, 0, 0]]
    print("all tests passed")
