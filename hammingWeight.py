# LC 191. Number of 1 Bits
# https://leetcode.com/problems/number-of-1-bits/


class Solution:
    # Pattern: Bit Manipulation, Brian Kernighan (template 15) -- O(1) time / O(1) space
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            n &= n - 1  # clears the lowest set bit
            res += 1
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sol.hammingWeight(11) == 3  # 1011
    assert sol.hammingWeight(128) == 1
    assert sol.hammingWeight(2147483645) == 30
    print("all tests passed")
