# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # def heightOfTree(self,root):
    #     if not root:
    #         return 0
        
    #     return 1 + max(self.heightOfTree(root.left),self.heightOfTree(root.right))

    # def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
    #     # length of the longest part and the number of edges that way 
    #     # diameter = height_left_subtree + hieght_right_subtree

    #     if not root:
    #         return 0
        
    #     height = self.heightOfTree(root.left) + self.heightOfTree(root.right)

    #     return max(height, self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right))

    def diameterOfBinaryTree(self,root):
        largest_diameter = 0 

        def height(root):
            if root is None: 
                return 0
            
            left_height = height(root.left)
            right_height = height(root.right)

            diameter = left_height + right_height

            # accessing global thing
            nonlocal largest_diameter

            largest_diameter = max(largest_diameter,diameter)

            return 1 + max(left_height, right_height)

        # do a DFS on the whole thing 
        height(root)
        return largest_diameter

