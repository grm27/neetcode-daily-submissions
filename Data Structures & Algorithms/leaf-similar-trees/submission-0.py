# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        leaves1, leaves2 = [], []

        def visit(node, leaves):
            if not node:
                return

            if not node.left and not node.right:
                leaves.append(node.val)
                return

            visit(node.left, leaves)
            visit(node.right, leaves)

        visit(root1, leaves1)
        visit(root2, leaves2)

        return leaves1 == leaves2
