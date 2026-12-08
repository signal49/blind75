# LC 104. Maximum Depth of Binary Tree
# https://leetcode.com/problems/maximum-depth-of-binary-tree/

from typing import Optional

from lc_utils import TreeNode, build_tree  # LeetCode provides TreeNode


class Solution:
    # Pattern: Tree DFS recursion (template 7, tree_dfs) -- O(n) time / O(h) space
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxDepth(build_tree([3, 9, 20, None, None, 15, 7])) == 3
    assert sol.maxDepth(build_tree([1, None, 2])) == 2
    assert sol.maxDepth(None) == 0
    print("all tests passed")
