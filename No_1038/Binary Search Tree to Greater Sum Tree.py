# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstToGst(self, root: TreeNode | None) -> TreeNode | None:
        running_sum = 0

        def reverse_inorder(node: TreeNode | None) -> None:
            nonlocal running_sum
            if not node:
                return

            reverse_inorder(node.right)
            running_sum += node.val
            node.val = running_sum
            reverse_inorder(node.left)

        reverse_inorder(root)
        return root
            