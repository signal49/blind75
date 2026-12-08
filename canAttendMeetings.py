# LC 252. Meeting Rooms (Premium)
# https://leetcode.com/problems/meeting-rooms/
# Free version: https://neetcode.io/problems/meeting-schedule

from typing import List


class Solution:
    # Pattern: Intervals, sort by start (template 14) -- O(n log n) time / O(1) space
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        intervals.sort(key=lambda x: x[0])
        for i in range(1, len(intervals)):
            if intervals[i][0] < intervals[i - 1][1]:  # starts before previous ends
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.canAttendMeetings([[0, 30], [5, 10], [15, 20]]) is False
    assert sol.canAttendMeetings([[7, 10], [2, 4]]) is True
    assert sol.canAttendMeetings([[1, 5], [5, 10]]) is True  # touching is fine
    assert sol.canAttendMeetings([]) is True
    print("all tests passed")
