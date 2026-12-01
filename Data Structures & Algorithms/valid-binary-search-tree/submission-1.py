# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def helper(currNode, l, g):
            if not currNode:
                return True
            if (currNode.val >= l or currNode.val <= g):
                return False
            return helper(currNode.left, currNode.val, g) and helper(currNode.right, l, currNode.val)
        return helper(root, float("inf"), -float("inf"))
            
        