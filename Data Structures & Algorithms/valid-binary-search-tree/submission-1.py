# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, upper_bound, lower_bound) -> bool:
            if not node:
                return True
            return (
                upper_bound > node.val > lower_bound and
                dfs(node.left, node.val, lower_bound) and
                dfs(node.right, upper_bound, node.val)
            )
        
        return dfs(root, float('inf'), float('-inf'))