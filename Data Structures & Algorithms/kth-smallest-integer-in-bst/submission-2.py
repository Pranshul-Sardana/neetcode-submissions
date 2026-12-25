# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        cnt = 0

        stack = []

        while stack or root:
            while root:
                # go left
                stack.append(root)
                root = root.left

            # Pop, update count
            root = stack.pop()
            cnt += 1
             
            # If found, return
            if cnt == k:
                return root.val

            # Go right
            root = root.right