# LC 3. Longest Substring Without Repeating Characters
# https://leetcode.com/problems/longest-substring-without-repeating-characters/


class Solution:
    # Pattern: Sliding Window, longest valid (template 3)
    # O(n) time / O(min(n, alphabet)) space
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        left = ans = 0
        for right, ch in enumerate(s):
            while ch in char_set:  # window invalid: shrink until ch is gone
                char_set.remove(s[left])
                left += 1
            char_set.add(ch)
            ans = max(ans, right - left + 1)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.lengthOfLongestSubstring("abcabcbb") == 3
    assert sol.lengthOfLongestSubstring("bbbbb") == 1
    assert sol.lengthOfLongestSubstring("pwwkew") == 3
    assert sol.lengthOfLongestSubstring("") == 0
    print("all tests passed")
