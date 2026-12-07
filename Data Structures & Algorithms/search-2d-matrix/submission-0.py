class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # given matrix
        # (1) each row is in ascending order
        # (2) last int of prev row < first int curr row

        # since we are given ascending order elements we can use a binary search allgo to 
        # decrease search space, we first do binary seach on final element of each row, i.e last col
        # then when we find possible row we fo binary search on the chosen row if element not found
        # in row we can return false since we are given hard condition (2)

        M = len(matrix)
        N = len(matrix[0])
        l = 0
        r = M-1 #lenght of column
        

        while (l < r): # use < since we are looking for boundary
            mid = l + (r-l) // 2
            if matrix[mid][N-1] >= target:
                r = mid
            else:
                l = mid + 1
    

        ROW = l
        l = 0
        r = N-1
        while (l<=r):
            mid = l + (r-l) // 2
            if matrix[ROW][mid] == target:
                return True
            if matrix[ROW][mid] > target:
                r = mid-1
            else:
                l = mid+1


        return False