# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        parent = {root: None}
        queue = deque([root])

        while p not in parent or q not in parent:
            node = queue.popleft()
            
            if node.left:
                parent[node.left] = node
                queue.append(node.left)
            if node.right:
                parent[node.right] = node
                queue.append(node.right)

        if parent[q] == p:
            return p
        if parent[p] == q:
            return q

        seenq, seenp = {q}, {p}

        pnode, qnode = p, q

        while True:

            if pnode:
                pnode = parent[pnode]
                if pnode:
                    seenp.add(pnode)
            if qnode:
                qnode = parent[qnode]
                if qnode:
                    seenq.add(qnode)

            if pnode in seenq:
                return pnode
            if qnode in seenp:
                return qnode

