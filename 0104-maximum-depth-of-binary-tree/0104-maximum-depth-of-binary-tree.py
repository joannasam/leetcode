# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root == None:
            return 0
        elif root.left == None and root.right == None:
            return 1
        else:
            l = self.maxDepth(root.left)
            r = self.maxDepth(root.right)
            if (r>l):
                return r+1
            else:
                return l+1
        