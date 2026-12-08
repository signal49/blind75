# LC 11. Container With Most Water
# https://leetcode.com/problems/container-with-most-water/

from typing import List


class Solution:
    # Pattern: Two Pointers, opposite direction (template 2) -- O(n) time / O(1) space
    def maxArea(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            area = min(height[left], height[right]) * (right - left)
            best = max(best, area)
            # The shorter wall limits the area; moving the taller one can't help.
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert sol.maxArea([1, 1]) == 1
    print("all tests passed")
