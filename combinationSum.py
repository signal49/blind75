# LC 39. Combination Sum
# https://leetcode.com/problems/combination-sum/

from typing import List


class Solution:
    # Pattern: Backtracking, combinations (template 10)
    # O(2^T) time (T = target / min candidate) / O(T) recursion depth
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(start: int, path: List[int], total: int) -> None:
            if total == target:
                res.append(path[:])  # copy: path keeps changing
                return
            if total > target:
                return
            # only pick from index start onward -> no duplicate orderings
            for i in range(start, len(candidates)):
                path.append(candidates[i])
                dfs(i, path, total + candidates[i])  # i (not i+1): reuse allowed
                path.pop()

        dfs(0, [], 0)
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.combinationSum([2, 3, 6, 7], 7)) == [[2, 2, 3], [7]]
    assert sorted(sol.combinationSum([2, 3, 5], 8)) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    assert sol.combinationSum([2], 1) == []
    print("all tests passed")
