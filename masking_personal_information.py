class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if not head:
            return head

        dummy = ListNode(0)
        dummy.next = head
        
        prev = dummy
        for i in range(left - 1):
            prev = prev.next
        
        current = prev.next
        for i in range(right - left):
            current = current.next
        
        afterRight = current.next
        current.next = None
        
        reversedHead = self.reverse(prev.next)
        
        prev.next = reversedHead
        
        tail = reversedHead
        while tail.next:
            tail = tail.next
        tail.next = afterRight
        
        return dummy.next

    def reverse(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        
        prev = None
        current = head
        while current:
            nextNode = current.next
            current.next = prev
            prev = current
            current = nextNode

        return prev
