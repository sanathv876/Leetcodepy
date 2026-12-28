class TreeNode(object):
    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right




class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:
            return True
        p_preorder =self.preOrder(p)
        q_preorder =self.preOrder(q)
        return p_preorder == q_preorder



    def preOrder(self,root):
        result = []
        if root is None:
            return [None]
        result.append(root.val)


        return result + self.preOrder(root.left) + self.preOrder(root.right)



p = TreeNode(1, TreeNode(2))
q = TreeNode(1, None, TreeNode(2))

print(Solution().isSameTree(p, q))