# LC 54. Spiral Matrix
# https://leetcode.com/problems/spiral-matrix/

from typing import List


class Solution:
    # Pattern: Matrix, shrinking 4 boundaries -- O(m·n) time / O(1) extra space
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        while top <= bottom and left <= right:
            for c in range(left, right + 1):  # top row, left -> right
                res.append(matrix[top][c])
            top += 1
            for r in range(top, bottom + 1):  # right column, top -> bottom
                res.append(matrix[r][right])
            right -= 1
            if top <= bottom:  # bottom row, right -> left (if a row is left)
                for c in range(right, left - 1, -1):
                    res.append(matrix[bottom][c])
                bottom -= 1
            if left <= right:  # left column, bottom -> top (if a column is left)
                for r in range(bottom, top - 1, -1):
                    res.append(matrix[r][left])
                left += 1
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sol.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert sol.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
    assert sol.spiralOrder([[1], [2], [3]]) == [1, 2, 3]
    print("all tests passed")
