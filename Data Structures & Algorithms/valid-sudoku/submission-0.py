class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        #basically 3 critera for board to be valid
        # col has no dups 1-9
        # row has no dups 1-9
        # each 3x3 matrix has no dups

        # 1.brute force approach check each sequentially

        #rows:
        # each row we create a new set to keep track of seen elements
        for row in board:
            seen = set()
            for r in row:
                if r == '.':
                    continue
                if r in seen:
                    return False
                else:
                    seen.add(r)

        #cols:
        for c in range(9):
            seen = set()
            for r in range(9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in seen:
                    return False
                else:
                    seen.add(board[r][c])

        #3x3's
        col_start = [0,3,6]
        row_start = [0,3,6]

        for row_s in row_start:
            for col_s in col_start:
                seen = set()
                # each 3x3 grid
                for r in range(row_s,row_s+3):
                    for c in range(col_s,col_s+3):
                        if board[r][c] == '.':
                            continue
                        if board[r][c] in seen:
                            return False
                        else:
                            seen.add(board[r][c])

        return True            




        