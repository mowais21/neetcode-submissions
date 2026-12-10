# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # before: node1 -> node2 -> node3 -> node4
        # after: node1 <- node2 <- node3
        # need to swap the links as we go along

        prev = None
        curr = head

        while curr:
            n = curr.next
            curr.next = prev

            prev = curr
            curr = n

        return prev
