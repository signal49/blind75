# LC 5. Longest Palindromic Substring
# https://leetcode.com/problems/longest-palindromic-substring/


class Solution:
    # Pattern: Expand around center (two pointers outward) -- O(n^2) time / O(1) space
    def longestPalindrome(self, s: str) -> str:
        best_l = best_r = 0  # inclusive bounds of best palindrome

        def expand(l: int, r: int):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return l + 1, r - 1  # last valid bounds

        for i in range(len(s)):
            for l, r in (expand(i, i), expand(i, i + 1)):  # odd, even length
                if r - l > best_r - best_l:
                    best_l, best_r = l, r
        return s[best_l : best_r + 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestPalindrome("babad") in ("bab", "aba")
    assert sol.longestPalindrome("cbbd") == "bb"
    assert sol.longestPalindrome("a") == "a"
    assert sol.longestPalindrome("forgeeksskeegfor") == "geeksskeeg"
    print("all tests passed")
