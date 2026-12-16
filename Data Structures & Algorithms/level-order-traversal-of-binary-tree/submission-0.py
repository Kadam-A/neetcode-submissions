# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        q = deque()
        q.append((root,0))
        res = defaultdict(list)
        # at every pop we add to list
        # hwo to we seperate via level?
        # add root:
        # go into loop
        # pop off stack 
        # look right, look left
        # add both to queue
        # add root to lsit then add to res, each node holds lvl which is +1 before

        lvl = 0
        while q:
            curr,lvl = q.popleft()
            if curr:
                res[lvl].append(curr.val)
                if curr.left:
                    q.append((curr.left,lvl+1))
                if curr.right:
                    q.append((curr.right,lvl+1))

        return list(res.values())       


          
        