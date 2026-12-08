# LC 23. Merge k Sorted Lists
# https://leetcode.com/problems/merge-k-sorted-lists/

import heapq
from typing import List, Optional

from lc_utils import ListNode, build_list, list_to_arr  # LeetCode provides ListNode


class Solution:
    # Pattern: Heap (template 9) + dummy node (template 6)
    # O(N log k) time / O(k) space   (N total nodes, k lists)
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        for i, node in enumerate(lists):
            if node:
                # i breaks ties so Python never tries to compare ListNodes
                heapq.heappush(heap, (node.val, i, node))

        dummy = tail = ListNode()
        while heap:
            _, i, node = heapq.heappop(heap)  # smallest head among all lists
            tail.next = node
            tail = node
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))
        return dummy.next


if __name__ == "__main__":
    sol = Solution()
    lists = [build_list([1, 4, 5]), build_list([1, 3, 4]), build_list([2, 6])]
    assert list_to_arr(sol.mergeKLists(lists)) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert list_to_arr(sol.mergeKLists([])) == []
    assert list_to_arr(sol.mergeKLists([None])) == []
    print("all tests passed")
