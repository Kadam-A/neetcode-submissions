# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        # the best appraoch i can think of is that we do dfs on both trees
        # at the same time and at any point if the left/right nodes dont match
        # or the val at th enode is different we return false

        self.equal = True




        def dfs(p: Optional[TreeNode], q: Optional[TreeNode]):
            # this will catch all occurances of difference
            if not p and not q: #clean case
                pass
            if p and not q:
                self.equal = False
                left = dfs(p.left,None)
                right = dfs(p.right,None)
            if q and not p:
                self.equal = False
                left = dfs(None,q.left)
                right = dfs(None,q.right)
            if p and q:
                if p.val != q.val:
                    self.equal = False
                left = dfs(p.left,q.left)
                right = dfs(p.right,q.right)
        dfs(p,q)
        return self.equal
        
            
        