# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(root):
            if root==None:
                return 
            left=dfs(root.left)
            right=dfs(root.right)
            if root==p or root==q:
                return root
            if left!= None and right!= None:
                return root
            if left!= None:
                return left
            return right
        return dfs(root)
        