class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        # choice: choose whether to open a new parenthesis or close?
        # constraint: 1. for every open parenthesis must close it
        #             2. must have at least n open parenthesis and n close parenthesis
        # find all possible valid apretnhesis open and close avail able



        # can use a dfs type solution
        # where at every next point we either use a open bracket or a close
        # must have counter then for open braket and close brakets on path
        # and once both are = n then complete 

        res = []

        def dfs(curr,opened,closed):

            # base case:
            if closed == opened == n:
                res.append(curr+'')
                return

            # choices:
            # the ( can never be less then ) if they are eqal then we start with (
            if opened <= closed:
                curr += '('
                dfs(curr,opened+1,closed)
            elif opened == n:
                curr += ')'
                dfs(curr,opened,closed+1)
            else:
                curr += ')'
                dfs(curr, opened,closed+1)
                curr = curr[:-1] + '('
                dfs(curr, opened+1,closed)

        dfs('',0,0)
        return res
