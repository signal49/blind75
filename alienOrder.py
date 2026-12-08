# LC 269. Alien Dictionary (Premium)
# https://leetcode.com/problems/alien-dictionary/
# Free version: https://neetcode.io/problems/foreign-dictionary

from collections import deque
from typing import List


class Solution:
    # Pattern: Topological Sort, Kahn's algorithm (template 12)
    # O(C) time (C = total chars in all words) / O(1) space (at most 26 letters)
    def alienOrder(self, words: List[str]) -> str:
        adj = {ch: set() for w in words for ch in w}
        indegree = {ch: 0 for ch in adj}

        for w1, w2 in zip(words, words[1:]):
            # invalid: a longer word comes before its own prefix ("abc" before "ab")
            if len(w1) > len(w2) and w1.startswith(w2):
                return ""
            for c1, c2 in zip(w1, w2):
                if c1 != c2:  # first difference tells us c1 < c2
                    if c2 not in adj[c1]:
                        adj[c1].add(c2)
                        indegree[c2] += 1
                    break  # later chars tell us nothing

        q = deque(ch for ch in adj if indegree[ch] == 0)
        order = []
        while q:
            ch = q.popleft()
            order.append(ch)
            for nxt in adj[ch]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    q.append(nxt)
        return "".join(order) if len(order) == len(adj) else ""  # cycle -> ""


def is_valid_order(words, order):
    """Any topological order is accepted, so check it instead of comparing strings."""
    if not order:
        return False
    rank = {ch: i for i, ch in enumerate(order)}
    keys = [[rank[ch] for ch in w] for w in words]
    return keys == sorted(keys) and set(order) == {ch for w in words for ch in w}


if __name__ == "__main__":
    sol = Solution()
    words = ["wrt", "wrf", "er", "ett", "rftt"]
    assert sol.alienOrder(words) == "wertf"
    assert is_valid_order(["z", "x"], sol.alienOrder(["z", "x"]))
    assert sol.alienOrder(["z", "x", "z"]) == ""  # cycle
    assert sol.alienOrder(["abc", "ab"]) == ""  # prefix rule broken
    print("all tests passed")
