# LC 91. Decode Ways
# https://leetcode.com/problems/decode-ways/


class Solution:
    # Pattern: 1-D DP from the right, rolling variables (template 13)
    # O(n) time / O(1) space
    def numDecodings(self, s: str) -> int:
        # dp[i] = ways to decode s[i:]; dp[n] = 1 (empty string has one decoding)
        next1, next2 = 1, 0  # dp[i+1], dp[i+2]
        for i in range(len(s) - 1, -1, -1):
            curr = 0
            if s[i] != "0":  # single digit 1-9
                curr = next1
                if i + 1 < len(s) and 10 <= int(s[i : i + 2]) <= 26:  # two digits
                    curr += next2
            next2, next1 = next1, curr
        return next1


if __name__ == "__main__":
    sol = Solution()
    assert sol.numDecodings("12") == 2  # "AB", "L"
    assert sol.numDecodings("226") == 3  # "BZ", "VF", "BBF"
    assert sol.numDecodings("06") == 0
    assert sol.numDecodings("10") == 1
    assert sol.numDecodings("2101") == 1
    print("all tests passed")
