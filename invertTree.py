# LC 226. Invert Binary Tree
# https://leetcode.com/problems/invert-binary-tree/

from typing import Optional

from lc_utils import TreeNode, build_tree, tree_to_arr  # LeetCode provides TreeNode


class Solution:
    # Pattern: Tree DFS recursion (template 7) -- O(n) time / O(h) space
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root


if __name__ == "__main__":
    sol = Solution()
    assert tree_to_arr(sol.invertTree(build_tree([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    assert tree_to_arr(sol.invertTree(build_tree([2, 1, 3]))) == [2, 3, 1]
    assert tree_to_arr(sol.invertTree(build_tree([]))) == []
    print("all tests passed")
