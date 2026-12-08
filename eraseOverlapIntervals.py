# LC 435. Non-overlapping Intervals
# https://leetcode.com/problems/non-overlapping-intervals/

from typing import List


class Solution:
    # Pattern: Intervals + Greedy (template 14) -- O(n log n) time / O(1) extra space
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[0])
        removed = 0
        prev_end = intervals[0][1]
        for start, end in intervals[1:]:
            if start < prev_end:  # overlap: remove one of the two...
                removed += 1
                prev_end = min(prev_end, end)  # ...keep the one ending sooner
            else:
                prev_end = end
        return removed


if __name__ == "__main__":
    sol = Solution()
    assert sol.eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert sol.eraseOverlapIntervals([[1, 2], [1, 2], [1, 2]]) == 2
    assert sol.eraseOverlapIntervals([[1, 2], [2, 3]]) == 0
    print("all tests passed")
