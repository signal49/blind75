# LC 253. Meeting Rooms II (Premium)
# https://leetcode.com/problems/meeting-rooms-ii/
# Free version: https://neetcode.io/problems/meeting-schedule-ii

from typing import List


class Solution:
    # Pattern: Intervals sweep with sorted starts/ends + two pointers
    # O(n log n) time / O(n) space
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        starts = sorted(s for s, _ in intervals)
        ends = sorted(e for _, e in intervals)
        rooms = best = 0
        s = e = 0
        while s < len(starts):
            if starts[s] < ends[e]:  # a meeting starts before the earliest one ends
                rooms += 1
                s += 1
            else:  # a meeting ended (end <= start frees the room first)
                rooms -= 1
                e += 1
            best = max(best, rooms)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.minMeetingRooms([[0, 30], [5, 10], [15, 20]]) == 2
    assert sol.minMeetingRooms([[7, 10], [2, 4]]) == 1
    assert sol.minMeetingRooms([[1, 5], [5, 10]]) == 1
    assert sol.minMeetingRooms([[1, 10], [2, 9], [3, 8]]) == 3
    print("all tests passed")
