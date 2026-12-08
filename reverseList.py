# LC 206. Reverse Linked List
# https://leetcode.com/problems/reverse-linked-list/

from typing import Optional

from lc_utils import ListNode, build_list, list_to_arr  # LeetCode provides ListNode


class Solution:
    # Pattern: Linked List reversal (template 6) -- O(n) time / O(1) space
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head
        while curr:
            nxt = curr.next  # save before we overwrite it
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

    # Recursive version (O(n) stack space) -- interviewers sometimes ask for both
    def reverseListRecursive(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        new_head = self.reverseListRecursive(head.next)
        head.next.next = head
        head.next = None
        return new_head


if __name__ == "__main__":
    sol = Solution()
    assert list_to_arr(sol.reverseList(build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert list_to_arr(sol.reverseList(build_list([1, 2]))) == [2, 1]
    assert list_to_arr(sol.reverseList(build_list([]))) == []
    assert list_to_arr(sol.reverseListRecursive(build_list([1, 2, 3]))) == [3, 2, 1]
    print("all tests passed")
