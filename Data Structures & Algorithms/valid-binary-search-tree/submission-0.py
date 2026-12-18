# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        result=[]
        def inoder(node):
            if node==None:
                return 
            inoder (node.left)
            result.append(node.val)
            inoder(node.right)
        inoder(root)
        for i in range(1,len(result)):
            if result[i]<=result[i-1]:
                return False
        return True
        