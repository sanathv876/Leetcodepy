# Definition for a binary tree node.
class TreeNode(object):
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right

class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        if root.left is None and root.right is None:
            return True







    def preOrder(self, root):
        result = []
        if root is None:
            return [None]
        result.append(root.val)
        return result+self.preOrder(root.left)+self.preOrder(root.right)



root = TreeNode(1, TreeNode(2,TreeNode(3),TreeNode(4)), TreeNode(2,TreeNode(4),TreeNode(3)))
root2 = TreeNode(1, TreeNode(2,None,TreeNode(3)), TreeNode(2,None,TreeNode(3)))
print(Solution().isSymmetric(root))
print(Solution().isSymmetric(root2))



