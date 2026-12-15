# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        pioneer = dummy
        surgeon = dummy

        for _ in range(n):
            pioneer = pioneer.next

        while pioneer.next:
            pioneer = pioneer.next
            surgeon = surgeon.next
        
        surgeon.next = surgeon.next.next
        return dummy.next

        