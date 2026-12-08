# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        res = False

        if not subRoot:
            return False
        
        def isSubTree(node, subNode):
            if not node and not subNode:
                return True
            if not node or not subNode:
                return False
            
            return (node.val == subNode.val and isSubTree(node.left, subNode.left) and isSubTree(node.right, subNode.right))
        
        def dfs(node):
            nonlocal res
            if not node:
                return
            
            if res:
                return
            
            if node.val == subRoot.val:
                res = isSubTree(node, subRoot)
            
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        return res