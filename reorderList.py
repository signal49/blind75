# LC 143. Reorder List
# https://leetcode.com/problems/reorder-list/

from typing import Optional

from lc_utils import ListNode, build_list, list_to_arr  # LeetCode provides ListNode


class Solution:
    # Pattern: Linked List -- find middle + reverse + merge (template 6)
    # O(n) time / O(1) space
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        # 1) find middle (slow ends at end of first half)
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2) reverse second half, cutting it off from the first
        prev, curr = None, slow.next
        slow.next = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 3) alternate-merge: first, second, first, second...
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2


if __name__ == "__main__":
    sol = Solution()
    for vals, expected in [([1, 2, 3, 4], [1, 4, 2, 3]), ([1, 2, 3, 4, 5], [1, 5, 2, 4, 3]), ([1], [1])]:
        head = build_list(vals)
        sol.reorderList(head)
        assert list_to_arr(head) == expected, (vals, list_to_arr(head))
    print("all tests passed")
