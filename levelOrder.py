# LC 102. Binary Tree Level Order Traversal
# https://leetcode.com/problems/binary-tree-level-order-traversal/

from collections import deque
from typing import List, Optional

from lc_utils import TreeNode, build_tree  # LeetCode provides TreeNode


class Solution:
    # Pattern: Tree BFS, level by level (template 7, tree_bfs) -- O(n) time / O(n) space
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res, q = [], deque([root])
        while q:
            level = []
            for _ in range(len(q)):  # exactly the nodes on this level
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(level)
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sol.levelOrder(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert sol.levelOrder(build_tree([1])) == [[1]]
    assert sol.levelOrder(None) == []
    print("all tests passed")
