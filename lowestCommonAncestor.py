# LC 235. Lowest Common Ancestor of a Binary Search Tree
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

from lc_utils import TreeNode, build_tree, find_node  # LeetCode provides TreeNode


class Solution:
    # Pattern: BST property walk (template 7) -- O(h) time / O(1) space
    def lowestCommonAncestor(self, root: "TreeNode", p: "TreeNode", q: "TreeNode") -> "TreeNode":
        curr = root
        while curr:
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left  # both in left subtree
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right  # both in right subtree
            else:
                return curr  # they split here (or curr is p/q) -> LCA


if __name__ == "__main__":
    sol = Solution()
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    lca = lambda a, b: sol.lowestCommonAncestor(root, find_node(root, a), find_node(root, b)).val
    assert lca(2, 8) == 6
    assert lca(2, 4) == 2
    assert lca(3, 5) == 4
    print("all tests passed")
