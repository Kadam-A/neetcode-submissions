# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        # apply a recursive dfs s.t the can check all sub trees are valid
        # w.r.t root

        # each node has its own bounds it must satisfy

        # L:0 -inf* < root < inf*
        # L:1 -in* < root.leftchild < root
        # L:1 root < root.rightchild < inf*
        # L:2 leftchild of root called L children:
        #  note: root of subtree affects children so it trickles down
        # recall: L:1 -inf* < root.leftchild < root*
        # L2:  -inf* < L.leftchild < L
        # L2:  L < L.rightchild < root*
        #... by this we can observe a pattern
        # left child of any parent has its right bound be parent
        # and its left be the parents left bound
        # for right child:
        # right bound = parent right bound
        # left bound = aprent

        def valid(root: Optional[TreeNode],left,right) -> bool:
            if not root:
                return True
            if not (left < root.val < right):
                return False
            # if curr root valid we look at children
            left_side = valid(root.left,left,root.val)
            right_side = valid(root.right,root.val,right)
            return left_side and right_side

        return valid(root,float('-inf'),float('inf'))

        