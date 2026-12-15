# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        pioneer = head
        surgeon = head

        cnt = 0

        while pioneer:
            cnt += 1
            pioneer = pioneer.next

        if cnt == n: return head.next

        steps = cnt - n - 1

        current = 0
        while current < steps:
            surgeon = surgeon.next
            current += 1
        
        
        surgeon.next = surgeon.next.next

        return head