# LC 133. Clone Graph
# https://leetcode.com/problems/clone-graph/

from typing import Optional

from lc_utils import Node  # LeetCode provides Node(val, neighbors)


class Solution:
    # Pattern: Graph DFS + hash map old -> new -- O(V + E) time / O(V) space
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        old_to_new = {}

        def dfs(n: "Node") -> "Node":
            if n in old_to_new:  # already cloned (also stops cycles)
                return old_to_new[n]
            copy = Node(n.val)
            old_to_new[n] = copy  # register BEFORE recursing into neighbors
            for nb in n.neighbors:
                copy.neighbors.append(dfs(nb))
            return copy

        return dfs(node) if node else None


def build_graph(adj):
    """adj[i] = 1-indexed neighbors of node i+1 (LeetCode's input format)."""
    if not adj:
        return None
    nodes = [Node(i + 1) for i in range(len(adj))]
    for i, nbrs in enumerate(adj):
        nodes[i].neighbors = [nodes[j - 1] for j in nbrs]
    return nodes[0]


def graph_to_adj(node):
    if not node:
        return []
    seen, stack = {node.val: node}, [node]
    while stack:
        for nb in stack.pop().neighbors:
            if nb.val not in seen:
                seen[nb.val] = nb
                stack.append(nb)
    return [[nb.val for nb in seen[v].neighbors] for v in sorted(seen)]


if __name__ == "__main__":
    sol = Solution()
    adj = [[2, 4], [1, 3], [2, 4], [1, 3]]
    original = build_graph(adj)
    clone = sol.cloneGraph(original)
    assert graph_to_adj(clone) == adj
    assert clone is not original and clone.neighbors[0] is not original.neighbors[0]  # deep copy
    assert graph_to_adj(sol.cloneGraph(build_graph([[]]))) == [[]]
    assert sol.cloneGraph(None) is None
    print("all tests passed")
