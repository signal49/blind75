# LC 1143. Longest Common Subsequence
# https://leetcode.com/problems/longest-common-subsequence/


class Solution:
    # Pattern: 2-D DP, dual sequence (template 13, dp_2d_lcs) -- O(m·n) time / O(m·n) space
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]  # dp[i][j] = LCS of text1[i:], text2[j:]
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]  # match: take it, move both
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])  # skip one side
        return dp[0][0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestCommonSubsequence("abcde", "ace") == 3
    assert sol.longestCommonSubsequence("abc", "abc") == 3
    assert sol.longestCommonSubsequence("abc", "def") == 0
    print("all tests passed")
