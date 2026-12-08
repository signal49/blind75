# LC 70. Climbing Stairs
# https://leetcode.com/problems/climbing-stairs/


class Solution:
    # Pattern: 1-D DP with rolling variables (template 13) -- O(n) time / O(1) space
    def climbStairs(self, n: int) -> int:
        # ways(i) = ways(i-1) + ways(i-2): last step was a 1 or a 2 (Fibonacci)
        prev2, prev1 = 1, 1  # ways(0), ways(1)
        for _ in range(2, n + 1):
            prev2, prev1 = prev1, prev1 + prev2
        return prev1


if __name__ == "__main__":
    sol = Solution()
    assert sol.climbStairs(1) == 1
    assert sol.climbStairs(2) == 2
    assert sol.climbStairs(3) == 3
    assert sol.climbStairs(5) == 8
    assert sol.climbStairs(45) == 1836311903
    print("all tests passed")
