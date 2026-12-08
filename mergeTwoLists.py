# LC 21. Merge Two Sorted Lists
# https://leetcode.com/problems/merge-two-sorted-lists/

from typing import Optional

from lc_utils import ListNode, build_list, list_to_arr  # LeetCode provides ListNode


class Solution:
    # Pattern: Linked List, dummy node (template 6) -- O(n + m) time / O(1) space
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = tail = ListNode()  # dummy avoids special-casing the head
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next, list1 = list1, list1.next
            else:
                tail.next, list2 = list2, list2.next
            tail = tail.next
        tail.next = list1 or list2  # attach whatever is left
        return dummy.next


if __name__ == "__main__":
    sol = Solution()
    assert list_to_arr(sol.mergeTwoLists(build_list([1, 2, 4]), build_list([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert list_to_arr(sol.mergeTwoLists(build_list([]), build_list([]))) == []
    assert list_to_arr(sol.mergeTwoLists(build_list([]), build_list([0]))) == [0]
    print("all tests passed")
