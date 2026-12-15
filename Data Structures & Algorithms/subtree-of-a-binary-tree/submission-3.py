# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        # while the curr root.val != subroot.val we jsut keep traversing th eoriginal root
        # if we finish traversing root and we never traverse subroot return false
        # if we find node match within root of subroot we begin dual traversal
        # if difference anywhere we return false

        # method we use dfs stack for outer traversal
        # then we use dfs recursive to dual traversal and give it pointer for both


        def dfs(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            if not p and not q:
                return True
            if p and not q:
                return False
            if q and not p:
                return False
            if p.val != q.val:
                return False
            left = dfs(p.left,q.left)
            right = dfs(p.right,q.right)
            return left and right

        # part 1
        stack = []
        valid = False
        if root:
            stack.append(root)

        


        while stack:
            curr = stack.pop()
            print(curr.val)
            if curr.val == subRoot.val:
                print('valid:',valid)
                val = dfs(curr,subRoot)
                print('curr:',curr.val,'sub:',subRoot.val,'dfs:',val)
                valid = valid or val

            if curr.right:
                stack.append(curr.right)
            if curr.left:
                stack.append(curr.left)

        
        # # part 2
        # # if we finished part 2 and this if false means not possible for subroot in root
        # if curr.val == subRoot.val: 
        #     return dfs(curr,subRoot)
        # else:
        #     return False
        return valid