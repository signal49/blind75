# LC 647. Palindromic Substrings
# https://leetcode.com/problems/palindromic-substrings/


class Solution:
    # Pattern: Expand around center -- O(n^2) time / O(1) space
    def countSubstrings(self, s: str) -> int:
        count = 0

        def expand(l: int, r: int) -> int:
            found = 0
            while l >= 0 and r < len(s) and s[l] == s[r]:
                found += 1  # every successful expansion is a new palindrome
                l -= 1
                r += 1
            return found

        for i in range(len(s)):
            count += expand(i, i)  # odd-length centers
            count += expand(i, i + 1)  # even-length centers
        return count


if __name__ == "__main__":
    sol = Solution()
    assert sol.countSubstrings("abc") == 3
    assert sol.countSubstrings("aaa") == 6
    print("all tests passed")
