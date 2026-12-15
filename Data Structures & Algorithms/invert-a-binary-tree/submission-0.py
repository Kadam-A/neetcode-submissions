# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # so given root, we want to swap right and left child node for each parent node
        # this can be treated as a recursive function or use a stack
        # dfs is more appropriate for this
        # given parent node we check left and right node, we continue moving until we reach leaf
        # then if no children we go to parent and swap the 2 nodes (l and r)
        # we repeated go back up until we reach root where we do last swap
        # after thinking i will swap as i go down the tree

        stack = [] #hold next node to process
        if root:
            stack.append(root)
        while stack:
            node = stack.pop()
            temp = node.left
            node.left = node.right
            node.right = temp
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

        return root
            
        