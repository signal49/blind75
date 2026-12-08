# LC 19. Remove Nth Node From End of List
# https://leetcode.com/problems/remove-nth-node-from-end-of-list/

from typing import Optional

from lc_utils import ListNode, build_list, list_to_arr  # LeetCode provides ListNode


class Solution:
    # Pattern: Linked List, dummy node + two pointers n apart (template 6)
    # O(n) time / O(1) space, one pass
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)  # handles removing the head itself
        slow = fast = dummy
        for _ in range(n):  # open a gap of n nodes
            fast = fast.next
        while fast.next:  # when fast is at the last node...
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next  # ...slow is just before the target
        return dummy.next


if __name__ == "__main__":
    sol = Solution()
    assert list_to_arr(sol.removeNthFromEnd(build_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert list_to_arr(sol.removeNthFromEnd(build_list([1]), 1)) == []
    assert list_to_arr(sol.removeNthFromEnd(build_list([1, 2]), 1)) == [1]
    assert list_to_arr(sol.removeNthFromEnd(build_list([1, 2]), 2)) == [2]
    print("all tests passed")
