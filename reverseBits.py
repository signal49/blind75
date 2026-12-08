# LC 190. Reverse Bits
# https://leetcode.com/problems/reverse-bits/


class Solution:
    # Pattern: Bit Manipulation -- O(1) time (32 steps) / O(1) space
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            bit = (n >> i) & 1  # i-th bit from the right
            res |= bit << (31 - i)  # goes to i-th position from the left
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sol.reverseBits(0b00000010100101000001111010011100) == 964176192
    assert sol.reverseBits(0b11111111111111111111111111111101) == 3221225471
    assert sol.reverseBits(1) == 2**31
    print("all tests passed")
