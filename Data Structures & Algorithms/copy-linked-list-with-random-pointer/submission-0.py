"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # We'll only create new Nodes as we loop through the LinkedList
        #   1. We need to be able to map a Node to its deep copy
        #   2. The random referenced Node might not be created by the time we are at the current Node (since it points to a random Node)

        # Copy:
        #   1. Copy val
        #   2. Copy next
        #   3. Copy next

        # def printList(head):
        #     curr = head

        #     while curr:
        #         print(curr.val)
        #         curr = curr.next

        #     print("Done")

        deepCopy = {}

        # Pass 1: Create a copy
        curr = head
        while curr:
            nnode = Node(x=curr.val)
            deepCopy[curr] = nnode
            curr = curr.next

        # Pass 2: Fill in the links
        curr = head
        while curr:
            ccurr = deepCopy[curr]
            cnext = deepCopy[curr.next] if curr.next else None
            crandom = deepCopy[curr.random] if curr.random else None

            ccurr.next = cnext
            ccurr.random = crandom

            curr = curr.next
        

        return deepCopy[head] if head else None


        