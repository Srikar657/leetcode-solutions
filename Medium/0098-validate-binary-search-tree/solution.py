# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isValidBST(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
    def inorder(self, root, l):
        if root == None:
            return l
        self.inorder(root.left, l)
        l.append(root.val)
        self.inorder(root.right, l)
        return l
    def isValidBST(self, root):
        l = []
        self.inorder(root, l)
        n = len(l)
        for i in range(n - 1):
            if l[i] >= l[i + 1]:
                return False
        return True
