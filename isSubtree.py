# LC 572. Subtree of Another Tree
# https://leetcode.com/problems/subtree-of-another-tree/

from typing import Optional

from lc_utils import TreeNode, build_tree  # LeetCode provides TreeNode


class Solution:
    # Pattern: Tree DFS recursion + Same Tree check (template 7)
    # O(n·m) time / O(h) space
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True  # empty tree is a subtree of anything
        if not root:
            return False
        if self.isSameTree(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not p or not q or p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


if __name__ == "__main__":
    sol = Solution()
    assert sol.isSubtree(build_tree([3, 4, 5, 1, 2]), build_tree([4, 1, 2])) is True
    assert sol.isSubtree(build_tree([3, 4, 5, 1, 2, None, None, None, None, 0]), build_tree([4, 1, 2])) is False
    print("all tests passed")
