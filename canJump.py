# LC 55. Jump Game
# https://leetcode.com/problems/jump-game/

from typing import List


class Solution:
    # Pattern: Greedy, shrink the goal backwards -- O(n) time / O(1) space
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1
        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= goal:  # from i we can reach the goal...
                goal = i  # ...so reaching i is now enough
        return goal == 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.canJump([2, 3, 1, 1, 4]) is True
    assert sol.canJump([3, 2, 1, 0, 4]) is False
    assert sol.canJump([0]) is True
    print("all tests passed")
