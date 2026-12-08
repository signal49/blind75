# LC 105. Construct Binary Tree from Preorder and Inorder Traversal
# https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

from typing import List, Optional

from lc_utils import TreeNode, tree_to_arr  # LeetCode provides TreeNode


class Solution:
    # Pattern: Tree DFS + hash map of inorder indices -- O(n) time / O(n) space
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {val: i for i, val in enumerate(inorder)}  # O(1) root lookup
        pre_iter = iter(preorder)  # preorder gives roots in the order we build them

        def build(lo: int, hi: int) -> Optional[TreeNode]:  # inorder[lo..hi]
            if lo > hi:
                return None
            root = TreeNode(next(pre_iter))
            mid = idx[root.val]  # left of mid -> left subtree, right -> right subtree
            root.left = build(lo, mid - 1)  # must build left first (preorder order)
            root.right = build(mid + 1, hi)
            return root

        return build(0, len(inorder) - 1)


if __name__ == "__main__":
    sol = Solution()
    assert tree_to_arr(sol.buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])) == [3, 9, 20, None, None, 15, 7]
    assert tree_to_arr(sol.buildTree([-1], [-1])) == [-1]
    assert tree_to_arr(sol.buildTree([1, 2], [1, 2])) == [1, None, 2]
    print("all tests passed")
