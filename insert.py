# LC 57. Insert Interval
# https://leetcode.com/problems/insert-interval/

from typing import List


class Solution:
    # Pattern: Intervals sweep (template 14) -- O(n) time / O(n) space
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        start, end = newInterval
        i, n = 0, len(intervals)

        while i < n and intervals[i][1] < start:  # 1) entirely before new
            res.append(intervals[i])
            i += 1
        while i < n and intervals[i][0] <= end:  # 2) overlapping: absorb into new
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1
        res.append([start, end])
        res.extend(intervals[i:])  # 3) entirely after new
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sol.insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert sol.insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]
    assert sol.insert([], [5, 7]) == [[5, 7]]
    assert sol.insert([[1, 5]], [6, 8]) == [[1, 5], [6, 8]]
    print("all tests passed")
