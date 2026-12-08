# LC 297. Serialize and Deserialize Binary Tree
# https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

from typing import Optional

from lc_utils import TreeNode, build_tree, tree_to_arr  # LeetCode provides TreeNode


class Codec:
    # Pattern: Preorder DFS with null markers -- O(n) time / O(n) space
    def serialize(self, root: Optional[TreeNode]) -> str:
        out = []

        def dfs(node):
            if not node:
                out.append("N")
                return
            out.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(out)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        tokens = iter(data.split(","))

        def dfs():  # consume tokens in the same preorder they were written
            tok = next(tokens)
            if tok == "N":
                return None
            node = TreeNode(int(tok))
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()


if __name__ == "__main__":
    c = Codec()
    for arr in [[1, 2, 3, None, None, 4, 5], [], [-1], [1, None, 2, None, 3]]:
        assert tree_to_arr(c.deserialize(c.serialize(build_tree(arr)))) == arr, arr
    print("all tests passed")
