# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        self.diameter = 0

        def dfs(root: Optional[TreeNode]) -> int:
            # each node has a max distance wihtin it
            if not root:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)
            print('val:',root.val, "left:",left,'right:',right)
            self.diameter = max(self.diameter, left+right)
            return max(left,right)+1
        dfs(root)
        return self.diameter