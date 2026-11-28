"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        # Handle edge case
        if not node:
            return None

        # Create a hashmap
        hm = {}

        def dfs(node):
            if node in hm:
                # return the value of node in hm
                return hm[node]

            # Create a copy node and save node val
            copy = Node(node.val)
            # Save the copy to hashmap
            hm[node] = copy

            # For every neighbour of node, expand (appned) the neighbor to the the copy with dfs
            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))

            # Return the copy
            return copy

        # Return dfs
        return dfs(node)
