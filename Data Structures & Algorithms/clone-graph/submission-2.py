
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        # let me first print all the nodes

        # traverse the graph?

        # use dfs

        self.res = {}
        # self.visited = set()

        def dfs(node,index):

            
            

            self.res[index] = Node(node.val,node.neighbors)
            # print('node=',index,'node val=',node.val)
            # # base case... no neighbors?
            # if not node.neighbors:
            #     return
            
            # go through choices
            for n in node.neighbors:
                if n.val in self.res:
                    continue
                dfs(n,n.val)

        if not node:
            return None
        dfs(node,1)
        
        for n in self.res:
            print('nodes=',n)
        # at this point all nodes are new but the neighbors are older copies
        for n in self.res.values():
            # print('node=',n.val)
            news = []
            for neigh in n.neighbors:
                # print('neighbor=',neigh.val)
                news.append(self.res[neigh.val])
            self.res[n.val].neighbors = news

        if self.res:
            return self.res[1]
        