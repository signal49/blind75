# LC 124. Binary Tree Maximum Path Sum
# https://leetcode.com/problems/binary-tree-maximum-path-sum/

from typing import Optional

from lc_utils import TreeNode, build_tree  # LeetCode provides TreeNode


class Solution:
    # Pattern: Tree DFS returning one value, tracking another globally (template 7)
    # O(n) time / O(h) space
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = float("-inf")

        def gain(node) -> int:
            """Max sum of a path going DOWN from node through at most one child."""
            nonlocal best
            if not node:
                return 0
            left = max(gain(node.left), 0)  # drop negative branches
            right = max(gain(node.right), 0)
            best = max(best, node.val + left + right)  # path that bends at node
            return node.val + max(left, right)  # parent can extend only one side

        gain(root)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxPathSum(build_tree([1, 2, 3])) == 6
    assert sol.maxPathSum(build_tree([-10, 9, 20, None, None, 15, 7])) == 42
    assert sol.maxPathSum(build_tree([-3])) == -3
    print("all tests passed")
