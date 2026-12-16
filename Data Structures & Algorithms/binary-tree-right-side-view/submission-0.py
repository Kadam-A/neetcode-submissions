# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        # simple appraoch always try to go for right child during traversal
        # until you reach certain depth
        # then you look for any other right most path that goes lower
        # always try to go right then mark lowest depth reached on rihgt path
        # look fo rnew node lower than current depth where we go slightly left


        stack, res = [], []
        max_depth = -1
        if root:
            stack.append((root,0))

        while stack:
            curr, depth = stack.pop()
            print("curr: ",curr.val,'depth:',depth,'max dep:',max_depth)
            if depth > max_depth:
                max_depth = depth
                res.append(curr.val)
            if curr.left:
                stack.append((curr.left,depth+1))
            if curr.right:
                stack.append((curr.right,depth+1))

        return res