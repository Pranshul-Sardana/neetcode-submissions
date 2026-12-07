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

        ## Challenge: Random ptr can't be attached to a node that is not created
        ## Do 2 passes

        # Lookup
        o2n = {None: None}
        
        # Clone the old list
        curr = head
        while curr:
            copy = Node(curr.val)
            o2n[curr] = copy
            curr = curr.next

        # Copy the values
        curr = head
        while curr:
            copy = o2n[curr]
            copy.next = o2n[curr.next]
            copy.random = o2n[curr.random]

            curr = curr.next

        return o2n[head]
            