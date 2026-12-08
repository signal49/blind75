# LC 98. Validate Binary Search Tree
# https://leetcode.com/problems/validate-binary-search-tree/

from typing import Optional

from lc_utils import TreeNode, build_tree  # LeetCode provides TreeNode


class Solution:
    # Pattern: Tree DFS with (low, high) bounds (template 7) -- O(n) time / O(h) space
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, low, high):
            if not node:
                return True
            if not (low < node.val < high):
                return False
            # everything on the left must stay < node.val, right must stay > node.val
            return dfs(node.left, low, node.val) and dfs(node.right, node.val, high)

        return dfs(root, float("-inf"), float("inf"))


if __name__ == "__main__":
    sol = Solution()
    assert sol.isValidBST(build_tree([2, 1, 3])) is True
    assert sol.isValidBST(build_tree([5, 1, 4, None, None, 3, 6])) is False
    # classic trap: 3 is a valid child of 4 but violates the root bound 5
    assert sol.isValidBST(build_tree([5, 4, 6, None, None, 3, 7])) is False
    assert sol.isValidBST(build_tree([2, 2, 2])) is False  # duplicates not allowed
    print("all tests passed")
