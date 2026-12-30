class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        # we would want to explore islands
        # and we would return the size of the largest island encountered

        self.max_area = 0
        self.visited = set()

        if grid:
            height = len(grid)
            width = len(grid[0])
        else:
            return self.max_area

        def get_neighbours(r,c):
            neighbours = []
            if r+1<height and grid[r+1][c] == 1:
                neighbours.append((r+1,c))
            if c+1<width and grid[r][c+1] == 1:
                neighbours.append((r,c+1))
            if r-1 >= 0 and grid[r-1][c] == 1:
                neighbours.append((r-1,c))
            if c-1 >= 0 and grid[r][c-1] == 1:
                neighbours.append((r,c-1))

            return neighbours


        
        def dfs(r,c):

            self.visited.add((r,c))

            size = 0
            # how to get size of island
            for pos in get_neighbours(r,c):
                i,j = pos
                if (i,j) in self.visited:
                    continue
                size+=dfs(i,j)
            return size+1


        for r in range(height):
            for c in range(width):
                if grid[r][c] == 1 and (r,c) not in self.visited:
                    size = dfs(r,c)
                    self.max_area = max(size, self.max_area)


        
        return self.max_area
        