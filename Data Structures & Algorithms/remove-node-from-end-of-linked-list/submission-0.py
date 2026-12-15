# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 2 pass
        # 1: Find the size of the list
        length = 0

        curr = head
        while curr:
            length += 1
            curr = curr.next

        # 2: Remove the element
        # Special case: Removing the head
        target = length - n + 1
        dummy = ListNode(next=head)
        curr = dummy
        currPointer = 0

        # print("length: ", length)
        # print("target: ", target) 

        while currPointer < target - 1:
            currPointer += 1
            curr = curr.next

        # print("curr: ", curr.val)
        # print("curr.next", curr.next.val)

        if curr.next:
            curr.next = curr.next.next

        return dummy.next

        
    
