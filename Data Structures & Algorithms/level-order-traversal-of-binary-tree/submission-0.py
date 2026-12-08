# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        queue = deque([root, "#"])
        result = []
        level = []

        while len(queue) > 1:
            node = queue.popleft()

            if node == "#":
                queue.append("#")
                result.append(level)
                level = []
                continue

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
            
            level.append(node.val)
        
        result.append(level)

        return result
