# LC 207. Course Schedule
# https://leetcode.com/problems/course-schedule/

from collections import defaultdict, deque
from typing import List


class Solution:
    # Pattern: Topological Sort, Kahn's algorithm (template 12)
    # O(V + E) time / O(V + E) space
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        indegree = [0] * numCourses
        for course, pre in prerequisites:  # pre must come before course
            adj[pre].append(course)
            indegree[course] += 1

        q = deque(i for i in range(numCourses) if indegree[i] == 0)
        taken = 0
        while q:
            node = q.popleft()
            taken += 1
            for nxt in adj[node]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:  # all its prerequisites are done
                    q.append(nxt)
        return taken == numCourses  # any leftover course sits on a cycle


if __name__ == "__main__":
    sol = Solution()
    assert sol.canFinish(2, [[1, 0]]) is True
    assert sol.canFinish(2, [[1, 0], [0, 1]]) is False
    assert sol.canFinish(5, [[1, 4], [2, 4], [3, 1], [3, 2]]) is True
    print("all tests passed")
