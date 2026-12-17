# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        # find number of good nodes?
        # given the entire trees nodes
        # if from node a -> b, where a = root and b any node from tree
        # if path from a -> b contains no node with val > b.val

        # must traverse entire tree
        # use global var to update number of good nodes

        # since paths are important dfs makes most sense

        # must keep track of largest node seen thru path
        # if node.val found larger than largest in path then good node and update largest node, will use tuple for each val in stack where (node,largest_val above in path)

        max_val_seen = float('-inf')
        n_good_nodes = 0
        stack = []

        if root:
            stack.append((root,max_val_seen))

        while stack:
            curr, max_val_seen = stack.pop()
            # print('curr val:',curr.val,'max:',max_val_seen)
            if curr.val >= max_val_seen:
                # print('good found!')
                n_good_nodes += 1
                max_val_seen = curr.val
            if curr.left:
                stack.append((curr.left,max_val_seen))
            if curr.right:
                stack.append((curr.right,max_val_seen))
        
        return n_good_nodes
        