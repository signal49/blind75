# LC 212. Word Search II
# https://leetcode.com/problems/word-search-ii/

from typing import List


class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None  # store the full word at its end node (saves rebuilding it)


class Solution:
    # Pattern: Trie (template 8) + grid Backtracking (template 10)
    # O(M·N·4^L) time / O(W·L) space for the trie
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for w in words:
            curr = root
            for ch in w:
                curr = curr.children.setdefault(ch, TrieNode())
            curr.word = w

        rows, cols = len(board), len(board[0])
        res = []

        def dfs(r: int, c: int, parent: TrieNode) -> None:
            ch = board[r][c]
            node = parent.children[ch]
            if node.word:
                res.append(node.word)
                node.word = None  # don't report the same word twice

            board[r][c] = "#"  # mark visited
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node.children:
                    dfs(nr, nc, node)
            board[r][c] = ch  # restore on backtrack

            if not node.children and not node.word:
                del parent.children[ch]  # prune finished branches -> avoids TLE

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)
        return res


if __name__ == "__main__":
    sol = Solution()
    board = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
    assert sorted(sol.findWords(board, ["oath", "pea", "eat", "rain"])) == ["eat", "oath"]
    assert sol.findWords([["a", "b"], ["c", "d"]], ["abcb"]) == []
    assert sol.findWords([["a"]], ["a", "a"]) == ["a"]
    print("all tests passed")
