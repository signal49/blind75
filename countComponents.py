# LC 323. Number of Connected Components in an Undirected Graph (Premium)
# https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/
# Free version: https://neetcode.io/problems/count-connected-components

from typing import List


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [1] * n
        self.components = n

    def find(self, x: int) -> int:
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False  # already connected
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx  # attach smaller tree under larger
        self.rank[rx] += self.rank[ry]
        self.components -= 1
        return True


class Solution:
    # Pattern: Union-Find (template 12) -- O(V + E·α(V)) time / O(V) space
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = UnionFind(n)  # start with n separate components
        for u, v in edges:
            uf.union(u, v)  # each successful merge removes one component
        return uf.components


if __name__ == "__main__":
    sol = Solution()
    assert sol.countComponents(5, [[0, 1], [1, 2], [3, 4]]) == 2
    assert sol.countComponents(5, [[0, 1], [1, 2], [2, 3], [3, 4]]) == 1
    assert sol.countComponents(3, []) == 3
    print("all tests passed")
