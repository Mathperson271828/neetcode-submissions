# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root.left and not root.right:
            return True

        def less(root, child): 
            if not child:
                return True
            if (child.val < root.val):
               return less(root, child.right)
        
        def greater(root, child): 
            if not child:
                return True
            if (child.val > root.val):
               return greater(root, child.left) 
        
        if root.left and root.right and greater(root, root.right) and less(root, root.left):
            return self.isValidBST(root.left) and self.isValidBST(root.right)
        elif root.left and not root.right and less(root, root.left):
            return self.isValidBST(root.left)
        elif root.right and not root.left and greater(root, root.right):
            return self.isValidBST(root.right)
        else:
            return False

        
        
