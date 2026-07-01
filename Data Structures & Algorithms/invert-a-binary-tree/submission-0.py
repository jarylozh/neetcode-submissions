# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, node: Optional[TreeNode] = None):
        if node is None:
            return
        
        self.helper(node.left)
        self.helper(node.right)
        
        ## swap 
        temp = node.left
        node.left = node.right
        node.right = temp

        return
    

    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None

        self.helper(root)
        return root
        
        
        
        