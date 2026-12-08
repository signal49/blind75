# LC 62. Unique Paths
# https://leetcode.com/problems/unique-paths/


class Solution:
    # Pattern: 2-D grid DP compressed to one row (template 13) -- O(m·n) time / O(n) space
    def uniquePaths(self, m: int, n: int) -> int:
        # row[c] = paths from (r, c) to the bottom-right corner
        row = [1] * n  # bottom row: only one way (go right)
        for _ in range(m - 1):
            for c in range(n - 2, -1, -1):
                row[c] = row[c] + row[c + 1]  # (paths from below) + (paths from right)
        return row[0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.uniquePaths(3, 7) == 28
    assert sol.uniquePaths(3, 2) == 3
    assert sol.uniquePaths(1, 1) == 1
    print("all tests passed")
