# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findSecondMinimumValue(self, root: TreeNode | None) -> int:
        if not root :
            return -1
        mn = [root.val]
        out = [float('inf')]
        def fun(node) :
            if not node :
                return
            if mn[0] < node.val < out[0] :
                out[0] = node.val
            if node.val < out[0] :
                fun(node.left)
                fun(node.right)

        fun(root)
        return out[0] if out[0] != float('inf') else -1