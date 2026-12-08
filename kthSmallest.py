# LC 230. Kth Smallest Element in a BST
# https://leetcode.com/problems/kth-smallest-element-in-a-bst/

from typing import Optional

from lc_utils import TreeNode, build_tree  # LeetCode provides TreeNode


class Solution:
    # Pattern: iterative inorder traversal (template 7) -- O(h + k) time / O(h) space
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack, curr = [], root
        while stack or curr:
            while curr:  # go as far left as possible
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()  # next node in sorted order
            k -= 1
            if k == 0:
                return curr.val
            curr = curr.right


if __name__ == "__main__":
    sol = Solution()
    assert sol.kthSmallest(build_tree([3, 1, 4, None, 2]), 1) == 1
    assert sol.kthSmallest(build_tree([5, 3, 6, 2, 4, None, None, 1]), 3) == 3
    print("all tests passed")
