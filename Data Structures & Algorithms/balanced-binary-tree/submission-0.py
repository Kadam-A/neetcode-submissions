# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        # will use a recursive approach to determine lenght of left and right side of a given node
        # if height btwn 2 sides grater than 1 then will update pointer to be false otherwise true

        self.balanced = True

        def dfs(root: Optional[TreeNode]) -> int:
            # base case null 
            if not root:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)
            print('val:',root.val,'left:',left,'right:',right)
            if left > right+1 or right > left+1:
                self.balanced = False
            return max(left,right)+1

        dfs(root)

        return self.balanced
        