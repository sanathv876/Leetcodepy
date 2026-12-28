#Given a binary tree, determine if it is height-balanced.
#A height-balanced binary tree is a binary tree in which the depth of the two subtrees of every node never differs by more than one.


# Definition for a binary tree node.
class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right


class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        if root is None:
            return True



















root = TreeNode(3,TreeNode(9),TreeNode(20,TreeNode(15),TreeNode(7)))
print(Solution().isBalanced(root))

root2 = TreeNode(1,TreeNode(2,TreeNode(3,TreeNode(4),TreeNode(4)),TreeNode(3)),TreeNode(2))
print(Solution().isBalanced(root2))


root3 = TreeNode(1,None,TreeNode(2,None,TreeNode(3)))
print(Solution().isBalanced(root3))

root4 = TreeNode(1,TreeNode(2,TreeNode(3,TreeNode(4))),TreeNode(2,None,TreeNode(3,None,TreeNode(4))))
print(Solution().isBalanced(root4))