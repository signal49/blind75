# LC 73. Set Matrix Zeroes
# https://leetcode.com/problems/set-matrix-zeroes/

from typing import List


class Solution:
    # Pattern: Matrix, first row/col as in-place markers -- O(m·n) time / O(1) space
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        row0_zero = any(matrix[0][c] == 0 for c in range(cols))  # row 0's own flag

        # 1) mark: matrix[0][c] = 0 -> zero column c; matrix[r][0] = 0 -> zero row r
        for r in range(1, rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0
                    matrix[r][0] = 0

        # 2) zero cells using the markers (skip row 0 for now)
        for r in range(1, rows):
            for c in range(cols - 1, -1, -1):  # right->left so column 0 is read last
                if matrix[0][c] == 0 or matrix[r][0] == 0:
                    matrix[r][c] = 0

        # 3) finally row 0 itself
        if row0_zero:
            for c in range(cols):
                matrix[0][c] = 0


if __name__ == "__main__":
    sol = Solution()
    for m, expected in [
        ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], [[1, 0, 1], [0, 0, 0], [1, 0, 1]]),
        ([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]], [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]),
        ([[1, 0, 3]], [[0, 0, 0]]),
        ([[1], [0], [3]], [[0], [0], [0]]),
    ]:
        sol.setZeroes(m)
        assert m == expected, m
    print("all tests passed")
