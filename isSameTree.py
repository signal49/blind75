# LC 100. Same Tree
# https://leetcode.com/problems/same-tree/

from typing import Optional

from lc_utils import TreeNode, build_tree  # LeetCode provides TreeNode


class Solution:
    # Pattern: Tree DFS recursion on two trees in lockstep (template 7)
    # O(n) time / O(h) space
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not p or not q or p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


if __name__ == "__main__":
    sol = Solution()
    assert sol.isSameTree(build_tree([1, 2, 3]), build_tree([1, 2, 3])) is True
    assert sol.isSameTree(build_tree([1, 2]), build_tree([1, None, 2])) is False
    assert sol.isSameTree(build_tree([1, 2, 1]), build_tree([1, 1, 2])) is False
    print("all tests passed")
