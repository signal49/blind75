# LC 139. Word Break
# https://leetcode.com/problems/word-break/

from typing import List


class Solution:
    # Pattern: 1-D DP from the right (template 13) -- O(n·m·k) time / O(n) space
    # (n = len(s), m = number of words, k = max word length)
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [False] * (n + 1)  # dp[i] = can s[i:] be segmented?
        dp[n] = True  # empty suffix
        for i in range(n - 1, -1, -1):
            for w in wordDict:
                if s.startswith(w, i) and dp[i + len(w)]:
                    dp[i] = True
                    break
        return dp[0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.wordBreak("leetcode", ["leet", "code"]) is True
    assert sol.wordBreak("applepenapple", ["apple", "pen"]) is True
    assert sol.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    print("all tests passed")
