# LC 141. Linked List Cycle
# https://leetcode.com/problems/linked-list-cycle/

from typing import Optional

from lc_utils import ListNode, build_list  # LeetCode provides ListNode


class Solution:
    # Pattern: Fast/Slow pointers, Floyd's cycle detection (template 6)
    # O(n) time / O(1) space
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:  # fast lapped slow -> loop
                return True
        return False  # fast hit the end -> no loop


def with_cycle(vals, pos):
    """Build a list whose tail links back to index pos (-1 = no cycle)."""
    head = build_list(vals)
    if pos >= 0:
        nodes, cur = [], head
        while cur:
            nodes.append(cur)
            cur = cur.next
        nodes[-1].next = nodes[pos]
    return head


if __name__ == "__main__":
    sol = Solution()
    assert sol.hasCycle(with_cycle([3, 2, 0, -4], 1)) is True
    assert sol.hasCycle(with_cycle([1, 2], 0)) is True
    assert sol.hasCycle(with_cycle([1], -1)) is False
    assert sol.hasCycle(None) is False
    print("all tests passed")
