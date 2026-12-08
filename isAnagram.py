# LC 242. Valid Anagram
# https://leetcode.com/problems/valid-anagram/

from collections import Counter


class Solution:
    # Pattern: Hash Map (frequency count) -- O(n) time / O(1) space (26 letters)
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return Counter(s) == Counter(t)


if __name__ == "__main__":
    sol = Solution()
    assert sol.isAnagram("anagram", "nagaram") is True
    assert sol.isAnagram("rat", "car") is False
    assert sol.isAnagram("a", "ab") is False
    assert sol.isAnagram("aacc", "ccac") is False
    assert sol.isAnagram("", "") is True
    print("all tests passed")
