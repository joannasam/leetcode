# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSeq(self, root1: TreeNode | None) -> List[int]:
        tree1, leafseq1 = [], []
        tree1.append(root1)
        while tree1:
            r = tree1.pop()
            if r.left:
                tree1.append(r.left)
            if r.right:
                tree1.append(r.right)
            if r.right == None and r.left == None:
                leafseq1.append(r.val)

        return leafseq1

    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:

        if self.leafSeq(root1) == self.leafSeq(root2):
            return True
        else:
            return False