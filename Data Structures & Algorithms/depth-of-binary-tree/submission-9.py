# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        if not root:
            return 0
            
        q = deque([root])
        depth = 0

        # Increment depth
        
        while q:
            for _ in range(len(q)):
                root = q.popleft()

                #if not root:
                #    continue
                
                if root.left:
                    q.append(root.left)
                if root.right:
                    q.append(root.right)
                    
            depth += 1
            

        return depth
            


