# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        # basically the first node match from p and q where their paths are the same form the root node
        # e.g if given root = [5,3,8,1,4,7,9,null,2], p = 3, q = 8
        # then path of p: 5 -> 3
        #               q: 5 -> 8
        # first match from destinastions is 5

        # p = 2: 5->3->1->2
        # q = 4: 5->3->4
        # first macth from destination = 3

        # could use dual traversal approach
        # where first divergence is the ancestor?
        curr = root
        m = curr.val
        val1 = p.val
        val2 = q.val

        while m != val1:
            print('m:',m,'val1:',val1,'val2',val2)
            if val1 < m and val2 < m:
                # go left valid ancestor lower
                curr = curr.left
                m = curr.val
                continue

            if val1 > m and val2 > m:
                # go right valid ancestor lower
                curr = curr.right
                m = curr.val
                continue
            
            # difference in direction
            # current point of divergence
            break
        return curr
            

        