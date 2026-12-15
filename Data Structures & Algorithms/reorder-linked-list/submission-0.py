# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # [0, 1, 2, 3, .., n-2, n-1] -> [0, n-1, 1, n-2, ...]

        # 1. Use a stack/list
        # We'll push Node values to a list as we go through it, popping through it will give us the reverse order
        # Time: O(n), Space: O(n)

        # 2. Separate the list at the mid-point, reverse the 2nd half, then combine the list
        # Time: O(n), Space: O(1)

        # 1. Finding the mid-point
        # Use a 2-pointer approach, when the fast pointer reaches the end, slow is the mid-point
        slow, fast = head, head
        # [1,2,3] -> 1,1 -> 2,3 -> 3, None
        # [1,2] -> 1,1 -> 2, None
        while fast.next and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next

        # Separate the 2 lists
        l1 = head
        l2 = slow.next
        slow.next = None

        # print("l1", l1.val)
        # print("l2", l2.val)

        # 2. Reverse the 2nd list
        # Special cases, starting and ending
        # Normal cases, somewhere in the middle
        # 1 -> 2 -> 3
        # 1 <- 2 -/> 3
        # 1 <- 2 <- 3

        prev = None
        curr = l2

        def printList(head):
            curr = head

            while curr is not None:
                print(curr.val)
                curr = curr.next

            print("#####")

        # printList(l1)
        # printList(l2)

        while curr is not None:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        h1 = l1
        h2 = prev

        # printList(h1)
        # printList(h2)

        # 3. Merge lists
        while h2:
            tmp1, tmp2 = h1.next, h2.next
            h1.next = h2
            h2.next = tmp1
            h1, h2 = tmp1, tmp2
        
        



        
            