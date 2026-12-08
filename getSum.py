# LC 371. Sum of Two Integers
# https://leetcode.com/problems/sum-of-two-integers/


class Solution:
    # Pattern: Bit Manipulation, add without + -- O(1) time (at most 32 loops) / O(1) space
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF  # keep 32 bits: Python ints are unbounded
        MAX_INT = 0x7FFFFFFF
        while b & MASK:
            carry = (a & b) << 1  # positions where both bits are 1 carry left
            a = a ^ b  # sum without the carry
            b = carry
        a &= MASK
        # if bit 31 is set the 32-bit result is negative: convert back to Python int
        return a if a <= MAX_INT else ~(a ^ MASK)


if __name__ == "__main__":
    sol = Solution()
    assert sol.getSum(1, 2) == 3
    assert sol.getSum(2, 3) == 5
    assert sol.getSum(-1, 1) == 0
    assert sol.getSum(-2, -3) == -5
    assert sol.getSum(-1000, 999) == -1
    print("all tests passed")
