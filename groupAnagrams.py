# LC 49. Group Anagrams
# https://leetcode.com/problems/group-anagrams/

from collections import defaultdict
from typing import List


class Solution:
    # Pattern: Hash Map (template 1) -- key = 26-letter count tuple
    # O(n·k) time / O(n·k) space   (n words, k = max word length)
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)  # count tuple -> words
        for s in strs:
            count = [0] * 26
            for ch in s:
                count[ord(ch) - ord("a")] += 1
            groups[tuple(count)].append(s)  # lists aren't hashable; tuples are
        return list(groups.values())


if __name__ == "__main__":
    sol = Solution()
    norm = lambda res: sorted(sorted(g) for g in res)
    assert norm(sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == norm(
        [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
    )
    assert sol.groupAnagrams([""]) == [[""]]
    assert sol.groupAnagrams(["a"]) == [["a"]]
    print("all tests passed")
