# LC 56. Merge Intervals
# https://leetcode.com/problems/merge-intervals/

from typing import List


class Solution:
    # Pattern: Intervals, sort by start + merge (template 14) -- O(n log n) time / O(n) space
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]
        for start, end in intervals[1:]:
            if start <= merged[-1][1]:  # overlaps the last merged interval
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged


if __name__ == "__main__":
    sol = Solution()
    assert sol.merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert sol.merge([[1, 4], [4, 5]]) == [[1, 5]]
    assert sol.merge([[1, 4], [2, 3]]) == [[1, 4]]  # contained interval
    print("all tests passed")
