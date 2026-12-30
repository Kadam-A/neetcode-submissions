class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        # find number of islands
        # we will iterate theough entire grid
        # when we find a piece of land we will get all neighbours
        # and visit all connected nodes until all are visited
        # we will track visited by set of visited ndoes
        # once we have no more land nodes to visit we increment gloabl island counter
        # then we repeat process until we have seen all nodes in graph
        # can either put every element seen in visited then when visited = size of grid done
        # or if we reach bottom right corner we are done.
        if grid:
            height = len(grid)
            width = len(grid[0])
        else:
            return 0
        
        self.total = 0
        self.visited = set()

        def get_neighbours(r,c) -> list:
            # get all neighbours for a given piece of land
            neighbours = []
            if r+1 < height and grid[r+1][c] == '1':
                neighbours.append((r+1,c))
            if c+1 < width and grid[r][c+1] == '1':
                neighbours.append((r,c+1))
            if r-1 >= 0 and grid[r-1][c] == '1':
                neighbours.append((r-1,c))
            if c-1 >= 0 and grid[r][c-1] == '1':
                neighbours.append((r,c-1))
            return neighbours

        # goal is to simply mark all seen nodes that will group all together as island
        def dfs(r,c):

            # base case:
            # would be no neightboars left? but thats handled by loop?
            
            self.visited.add((r,c))

            # choices:
            for pos in get_neighbours(r,c):
                i,j = pos
                if pos in self.visited: #skip seen
                    continue
                dfs(i,j)
            
                
        
        for r in range(height):
            for c in range(width):
                if grid[r][c] == '1' and (r,c) not in self.visited: # land found
                    dfs(r,c)
                    self.total+=1 # meaning we have seen all children of this node?


        
        return self.total
            
            

        