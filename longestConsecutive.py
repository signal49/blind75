# LC 128. Longest Consecutive Sequence
# https://leetcode.com/problems/longest-consecutive-sequence/

from typing import List


class Solution:
    # Pattern: Hash Set -- O(n) time / O(n) space
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        best = 0
        for x in num_set:
            if x - 1 not in num_set:  # x starts a sequence; only count from starts
                length = 1
                while x + length in num_set:
                    length += 1
                best = max(best, length)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestConsecutive([100, 4, 200, 1, 3, 2]) == 4
    assert sol.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert sol.longestConsecutive([]) == 0
    print("all tests passed")
