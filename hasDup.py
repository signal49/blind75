# LC 217. Contains Duplicate
# https://leetcode.com/problems/contains-duplicate/

from typing import List


class Solution:
    # Pattern: Hash Set (seen-before lookup) -- O(n) time / O(n) space
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False

    # LeetCode's method name for problem 217
    containsDuplicate = hasDuplicate


if __name__ == "__main__":
    s = Solution()
    assert s.hasDuplicate([1, 2, 3, 1]) is True
    assert s.hasDuplicate([1, 2, 3, 4]) is False
    assert s.hasDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    assert s.hasDuplicate([]) is False
    print("all tests passed")
