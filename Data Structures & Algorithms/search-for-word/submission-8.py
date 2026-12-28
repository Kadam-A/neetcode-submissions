class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        # Given constraints:
        # 1 <= board.length, board[i].length <= 5
        # 1 <= word.length <= 10
        # board and word consists of only lowercase and uppercase English letters.

        # choices: at each point can poick either horizonal or vertical neighbor to curr cell
        # constraint: cannot repeat cell in a word subset
        #             
        # goal : find the target word subset in path

        # how do we find all possible word subset?
        # if we can do that then we can constrain the valid paths
        # we must do a sort of once an index is passed we cannot use it again
        # in order to ensure no index repeated

        # at each point we create a backtrack for all available paths
        # can also have a hashset that contains all see paths? so instead of index ordering
        # we simply have a set for each path to ensure each path uses a uniqu cell
        # we can exit the path once there are no more paths to take
        # or our current path string contains the word

        # if word found in reverse i.e tac and want word cat? then we shoudl aller reverse or 
        # same word as word found otherwise nothing is allowed

        self.found = False

        # see if board is valid
        if board and len(board)*len(board[0]) < len(word):
            return False

        # see if all chars in word are in board:
        alpha = [0] * 26
        


        # find all cells that start with where word starts
        valid_starts = []
        for r in range(len(board)):
            for c in range(len(board[0])):
                alpha[ord(board[r][c].lower())-ord('a')]+=1

                if board[r][c] == word[0]:
                    valid_starts.append((r,c))
        # print(valid_starts, len(valid_starts))

        for w in word:
            alpha[ord(w.lower()) - ord('a')]-=1
            if alpha[ord(w.lower()) - ord('a')] < 0:
                return False # means somehting found in word and not in board     


        def backtrack(subset,seen,r,c):
            # basecase:
            # valid found
            # print('subset:', subset)
            if word == subset or word == subset[::-1]:
                self.found = True
                return
            # print(r,c,len(board),len(board[0]))
            if r+1 < len(board): #up
                # print('in up')
                if (r+1,c) not in seen:
                    seen.add((r+1,c))
                    pre = subset[:]
                    subset += board[r+1][c]
                    backtrack(subset,seen,r+1,c)
                    # undo
                    seen.remove((r+1,c))
                    subset = pre[:]
                    # bracktrack(subset,seen,r+1,c)
            if c+1 < len(board[0]): # right
                # print('in right')
                if (r,c+1) not in seen:
                    seen.add((r,c+1))
                    pre = subset[:]
                    subset += board[r][c+1]
                    backtrack(subset,seen,r,c+1)
                    # undo
                    seen.remove((r,c+1))
                    subset = pre[:]
                    # backtrack(subset,seen,r,c+1)
            if r-1 >= 0: # down
                # print('in down')
                if (r-1,c) not in seen:
                    seen.add((r-1,c))
                    pre = subset[:]
                    subset += board[r-1][c]
                    backtrack(subset,seen,r-1,c)
                    # undo
                    seen.remove((r-1,c))
                    subset = pre[:]
                    # backtrack(subset,seen,r-1,c)

            if c-1 >= 0: # left
                # print('in right')
                if (r,c-1) not in seen:
                    seen.add((r,c-1))
                    pre = subset[:]
                    subset += board[r][c-1]
                    backtrack(subset,seen,r,c-1)
                    # undo
                    seen.remove((r,c-1))
                    subset = pre[:]
                    # backtrack(subset,seen,r,c-1)

        for r,c in valid_starts:
            backtrack(board[r][c],set(),r,c)


        # def backtrack(subset, seen, r, c):

        #     # basecase:
        #     # valid found
        #     print('subset:', subset)
        #     if word in subset or word in subset[::-1]:
        #         self.found = True
        #         return

            
            
        #     # backtrack if possible path in that direction otherwise not

        #     for i in range(r,len(board)):
        #         for j in range(c, len(board)):
        #     # for the current cell i,j we will try each direction
        #             if i+1 < len(board): #up
        #                 if (i+1,j) not in seen:
        #                     seen.add((i+1,j))
        #                     pre = subset[:]
        #                     subset += board[i+1][j]
        #                     backtrack(subset,seen,i+1,j)
        #                     # undo
        #                     seen.remove((i+1,j))
        #                     subset = pre[:]
        #             if j+1 < len(board[0]): # right
        #                 if (i,j+1) not in seen:
        #                     seen.add((i,j+1))
        #                     pre = subset[:]
        #                     subset += board[i][j+1]
        #                     backtrack(subset,seen,i,j+1)
        #                     # undo
        #                     seen.remove((i,j+1))
        #                     subset = pre[:]
        #             if i-1 > 0: # down
        #                 if (i-1,j) not in seen:
        #                     seen.add((i-1,j))
        #                     pre = subset[:]
        #                     subset += board[i-1][j]
        #                     backtrack(subset,seen,i-1,j)
        #                     # undo
        #                     seen.remove((i-1,j))
        #                     subset = pre[:]
        #             if c-1 > 0: # left
        #                 if (i,c-1) not in seen:
        #                     seen.add((i,j-1))
        #                     pre = subset[:]
        #                     subset += board[i][j-1]
        #                     backtrack(subset,seen,i,j-1)
        #                     # undo
        #                     seen.remove((i,j-1))
        #                     subset = pre[:]

            
            # if r+1 < len(board): #up
            #     if (r+1,c) not in seen:
            #         seen.add((r+1,c))
            #         pre = subset[:]
            #         subset += board[r+1][c]
            #         backtrack(subset,seen,r+1,c)
            #         # undo
            #         seen.remove((r+1,c))
            #         subset = pre[:]
            #         bracktrack(subset,seen,r+1,c)
            # if c+1 < len(board[0]): # right
            #     if (r,c+1) not in seen:
            #         seen.add((r,c+1))
            #         pre = subset[:]
            #         subset += board[r][c+1]
            #         backtrack(subset,seen,r,c+1)
            #         # undo
            #         seen.remove((r,c+1))
            #         subset = pre[:]
            #         backtrack(subset,seen,r,c+1)
            # if r-1 > 0: # down
            #     if (i-1,c) not in seen:
            #         seen.add((r-1,c))
            #         pre = subset[:]
            #         subset += board[r-1][c]
            #         backtrack(subset,seen,r-1,c)
            #         # undo
            #         seen.remove((r-1,c))
            #         subset = pre[:]
            #         backtrack(subset,seen,r-1,c)

            # if c-1 > 0: # left
            #     if (r,c-1) not in seen:
            #         seen.add((r,c-1))
            #         pre = subset[:]
            #         subset += board[r][c-1]
            #         backtrack(subset,seen,r,c-1)
            #         # undo
            #         seen.remove((r,c-1))
            #         subset = pre[:]
            #         backtrack(subset,seen,r,c-1)




        
        
        return self.found


        