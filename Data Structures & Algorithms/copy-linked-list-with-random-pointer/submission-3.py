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

        on_map = {None: None}

        # Create values
        cur = head
        while cur:
            copy = Node(cur.val) # Does it create a new memory allocation?
            on_map[cur] = copy

            cur = cur.next

        # Link
        cur = head
        while cur:
            copy = on_map[cur]
            copy.next = on_map[cur.next]
            copy.random = on_map[cur.random]

            cur = cur.next

        return on_map[head]