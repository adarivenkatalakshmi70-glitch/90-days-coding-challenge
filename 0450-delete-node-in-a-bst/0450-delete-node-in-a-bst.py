# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if root is None:
            return None
        if key <root.val:
            root.left=self.deleteNode(root.left,key)
        elif key>root.val:
            root.right=self.deleteNode(root.right,key)
        else:
            #leaf node
            if root.left is None and root.right is None :
                return None
            #having one child 
            elif root.left is None:
                return root.right
            elif root.right is None:
                return root.left 
            else:
                #having two childs
                temp=root.right
                while temp.left:
                    temp = temp.left

                root.val= temp.val

                root.right = self.deleteNode(root.right, temp.val)
        return root 
        


