# LC 76. Minimum Window Substring
# https://leetcode.com/problems/minimum-window-substring/

from collections import Counter


class Solution:
    # Pattern: Sliding Window, shortest valid (template 3) -- O(n + m) time / O(m) space
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)  # how many more of each char the window needs
        missing = len(t)  # total chars still missing
        left = best_start = 0
        best_len = float("inf")

        for right, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1  # may go negative: window has extras

            while missing == 0:  # valid: shrink to minimize
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left
                need[s[left]] += 1
                if need[s[left]] > 0:  # dropped a char we actually needed
                    missing += 1
                left += 1

        return "" if best_len == float("inf") else s[best_start : best_start + best_len]


if __name__ == "__main__":
    sol = Solution()
    assert sol.minWindow("ADOBECODEBANC", "ABC") == "BANC"
    assert sol.minWindow("a", "a") == "a"
    assert sol.minWindow("a", "aa") == ""
    print("all tests passed")
