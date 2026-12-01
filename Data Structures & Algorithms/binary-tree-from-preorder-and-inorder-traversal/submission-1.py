# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        root_dict = {val: i for i, val in enumerate(inorder)}

        def helper(pre_idx, left_idx, right_idx):
            if left_idx > right_idx:
                return None

            val = preorder[pre_idx]
            root_idx = root_dict[val]
            left_size = root_idx - left_idx

            root = TreeNode(val)

            root.left = helper(pre_idx + 1, left_idx, root_idx - 1)
            root.right = helper(pre_idx + left_size + 1, root_idx + 1, right_idx)

            return root

        return helper(0, 0, len(inorder) - 1)

        