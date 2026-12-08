# LC 417. Pacific Atlantic Water Flow
# https://leetcode.com/problems/pacific-atlantic-water-flow/

from typing import List


class Solution:
    # Pattern: multi-source Grid DFS, reversed flow (template 11)
    # O(M·N) time / O(M·N) space
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        pacific, atlantic = set(), set()

        def dfs(r: int, c: int, reach: set) -> None:
            reach.add((r, c))
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and (nr, nc) not in reach
                    and heights[nr][nc] >= heights[r][c]  # walk UPHILL from the ocean
                ):
                    dfs(nr, nc, reach)

        for c in range(cols):
            dfs(0, c, pacific)  # top edge touches Pacific
            dfs(rows - 1, c, atlantic)  # bottom edge touches Atlantic
        for r in range(rows):
            dfs(r, 0, pacific)  # left edge -> Pacific
            dfs(r, cols - 1, atlantic)  # right edge -> Atlantic

        return [[r, c] for r, c in pacific & atlantic]


if __name__ == "__main__":
    sol = Solution()
    heights = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
    expected = [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
    assert sorted(sol.pacificAtlantic(heights)) == expected
    assert sol.pacificAtlantic([[1]]) == [[0, 0]]
    print("all tests passed")
