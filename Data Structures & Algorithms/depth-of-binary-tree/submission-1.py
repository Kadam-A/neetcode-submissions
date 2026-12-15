# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode], height=0) -> int:
        # dfs since we will hae to traverse until leaf and check if this leaf is lower than lowest leaf
        # with this appraoch we either need tuple stack or recurisve
        # height
        # base case
        h1,h2 = height,height
        
        if not root:
            return height
        height += 1
        print('val: ',root.val,'h: ', height)
        if root.left:
            h1 = self.maxDepth(root.left,height)
        if root.right:
            h2 = self.maxDepth(root.right,height)
        print('root: ',root.val,'h1:',h1,'h2:',h2)
        return max(h1,h2,height)
            


        