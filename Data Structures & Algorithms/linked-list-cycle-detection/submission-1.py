# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        singleStep = head
        doubleStep = head.next if head else None

        while singleStep is not None and doubleStep is not None:
            # print("singleStep: ", singleStep.val)
            # print("doubleStep: ", doubleStep.val)
            if singleStep == doubleStep:
                return True

            singleStep = singleStep.next
            doubleStep = doubleStep.next.next if doubleStep.next else None

        return False