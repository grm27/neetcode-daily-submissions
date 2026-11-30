# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head

        nxt = head.next
        p = head

        while nxt:
            if p.val != nxt.val:
                p.next = nxt
                p = nxt
            nxt = nxt.next

        p.next = nxt
        return head
