# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        carry = 0
        prev = dummy

        while l1 or l2:
            curSum = carry
            if l1:
                curSum += l1.val
            if l2:
                curSum += l2.val

            newVal = curSum % 10
            carry = curSum // 10

            prev.next = ListNode(val=newVal)

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

            prev = prev.next

        if carry:
            prev.next = ListNode(val=carry)

        return dummy.next