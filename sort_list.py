from typing import List, Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    """
    LeetCode 148: Sort List
    https://leetcode.com/problems/sort-list/

    Core Concept: Divide and Conquer (Merge Sort on Linked List)
    Why it matters: Sorts a linked list in O(n log n) time with O(1) auxiliary space.
                   Tests your ability to adapt Merge Sort to a non-array data structure.

    Key Insights:
    - Use slow/fast pointers to find the middle (like Linked List Cycle detection)
    - Recursively split at midpoint, then merge sorted halves
    - Bottom-up (iterative) merge sort can achieve O(1) space for the sort itself
    - Top-down recursive approach uses O(log n) stack space (acceptable)

    Complexity:
    - Time:  O(n log n)
    - Space: O(log n) for recursion stack (can be O(1) with bottom-up)
    """
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Recursive approach (top-down merge sort)
        if not head or not head.next:
            return head

        # 1. Find the middle node using slow/fast pointers
        slow, fast = head, head
        prev = slow
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        # prev stops at node before middle (used to split)
        prev.next = None

        # 2. Recursively sort both halves
        left = self.sortList(head)
        right = self.sortList(slow)

        # 3. Merge sorted halves
        return self._merge(left, right)

    def _merge(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        curr = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next

        curr.next = l1 or l2
        return dummy.next


# ── Helper functions for testing ──────────────────────────────────────────────

def list_to_linked(arr: List[int]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr = dummy
    for v in arr:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next

def linked_to_list(head: Optional[ListNode]) -> List[int]:
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result

if __name__ == "__main__":
    sol = Solution()

    # Test case
    head = list_to_linked([-1, 5, 3, 4, 0])
    sorted_head = sol.sortList(head)
    print(linked_to_list(sorted_head))  # Expected: [0, -1, 3, 4, 5]