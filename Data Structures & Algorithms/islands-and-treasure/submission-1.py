class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        # since it is an unweighted graph traversal where we want the shortest distance
        # we can use bfs where each node has a counter to nearest chest that willl return once
        # we return to that node

        # cycle could exist keep visited node
        # in place modification

        # time complexity should be O(n)
        # space complexity is O(n) for the set that keeps track of seen nodes aswell as queue

        # the method to do this could be
        # we start from the chest position and spread out
        # and everytime we go to a vallid  neighbour we increase cost by 1
        # thus when entire graph has been visited we know we have updated alll values accordingly


        pos = []

        w = len(grid[0])
        h = len(grid)

        

        def get_neighbors(r,c):
            neighbors = []
            # account for walls and chest
            if r+1 < h and grid[r+1][c] not in (0,-1):
                neighbors.append((r+1,c))
            if c+1 < w and grid[r][c+1] not in (0,-1):
                neighbors.append((r,c+1))
            if c-1 >= 0 and grid[r][c-1] not in (0,-1):
                neighbors.append((r,c-1))
            if r-1 >= 0 and grid[r-1][c] not in (0,-1):
                neighbors.append((r-1,c))
            return neighbors


        def bfs():
            visited = set()

            while queue:
                r,c,dist = queue.popleft()
                curr = grid[r][c]

                for neigh in get_neighbors(r,c):
                    i,j = neigh
                    if neigh in visited:
                        continue
                    # walls will be ingnored in the get_neighbors func
                    # also will ignore other chests
                    grid[i][j] = min(grid[i][j],dist+1)
                    visited.add(neigh)
                    queue.append((i,j,dist+1))
                    

        
        ## now we will do bfs from every chest position
        ## and we willl reset the visited nodes for each bfs
        # and if our curr distance less than one in cell we will overwrite it
        queue = deque()
        for i in range(h):
            for j in range(w):
                if grid[i][j] == 0:
                    queue.append((i,j,0))

        bfs()
        
        


        pass

        