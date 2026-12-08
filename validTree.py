# LC 261. Graph Valid Tree (Premium)
# https://leetcode.com/problems/graph-valid-tree/
# Free version: https://neetcode.io/problems/valid-tree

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
            return False  # already connected -> this edge makes a cycle
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.rank[rx] += self.rank[ry]
        self.components -= 1
        return True


class Solution:
    # Pattern: Union-Find (template 12) -- O(V + E·α(V)) time / O(V) space
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # A tree on n nodes has exactly n - 1 edges...
        if len(edges) != n - 1:
            return False
        # ...and no cycles (which, with n - 1 edges, also means it's connected)
        uf = UnionFind(n)
        for u, v in edges:
            if not uf.union(u, v):
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.validTree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) is True
    assert sol.validTree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) is False
    assert sol.validTree(4, [[0, 1], [2, 3]]) is False  # disconnected
    assert sol.validTree(1, []) is True
    print("all tests passed")
