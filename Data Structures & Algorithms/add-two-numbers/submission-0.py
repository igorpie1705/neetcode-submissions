# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        num1 = 0
        multiplier = 1
        while l1:
            num1 += multiplier * l1.val
            multiplier *= 10
            l1 = l1.next
        
        num2 = 0
        multiplier = 1
        while l2:
            num2 += multiplier * l2.val
            multiplier *= 10
            l2 = l2.next

        num_sum = list(str(num1 + num2))
        num_sum.reverse()
        
        dummy = ListNode(0)
        output = dummy

        for num in num_sum:
            output.next = ListNode(int(num))
            output = output.next
        return dummy.next

