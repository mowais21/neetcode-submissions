# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # while there are 2 lists, add one element from either depending on how small

        head = ListNode()
        curr = head

        curr1 = list1
        curr2 = list2

        # how do we keep head stored
        # what to do with the node we move to the new list
        while curr1 or curr2:
            # either progress in list1 or list2
            if curr1 and curr2:
                if curr1.val < curr2.val:
                    curr.next = curr1
                    curr1 = curr1.next
                else:
                    curr.next = curr2
                    curr2 = curr2.next
            else:
                if curr1 is None:
                    curr.next = curr2
                    curr2 = None
                else:
                    curr.next = curr1
                    curr1 = None
                
            curr = curr.next

        return head.next