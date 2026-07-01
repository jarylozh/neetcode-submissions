# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, node: Optional[TreeNode], count: int = 0) -> int | None:
        if not node:
            return count
        left = self.helper(node.left, count + 1)
        right = self.helper(node.right, count + 1)
        if left > right:
            return left
        else:
            return right
        

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.helper(root, 0)
        
        