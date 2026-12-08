# LC 200. Number of Islands
# https://leetcode.com/problems/number-of-islands/

from collections import deque
from typing import List


class Solution:
    # Pattern: Grid BFS flood fill (template 11) -- O(M·N) time / O(M·N) space
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def bfs(r: int, c: int) -> None:  # mark the whole island visited
            q = deque([(r, c)])
            visited.add((r, c))
            while q:
                cr, cc = q.popleft()
                for dr, dc in dirs:
                    nr, nc = cr + dr, cc + dc
                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and (nr, nc) not in visited
                        and grid[nr][nc] == "1"
                    ):
                        visited.add((nr, nc))
                        q.append((nr, nc))

        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visited:
                    bfs(r, c)  # each new unvisited land cell = a new island
                    count += 1
        return count


if __name__ == "__main__":
    sol = Solution()
    g1 = [list("11110"), list("11010"), list("11000"), list("00000")]
    g2 = [list("11000"), list("11000"), list("00100"), list("00011")]
    assert sol.numIslands(g1) == 1
    assert sol.numIslands(g2) == 3
    print("all tests passed")
