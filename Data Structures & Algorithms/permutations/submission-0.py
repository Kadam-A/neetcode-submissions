class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        # choice: at each point choose a number from nums
        # contraints: 1. a number cannot be repeated once chosen
        #             2. at each point number of choices decreases by one until only one choice left
        # goal: find all possible permutations

        # how will i determine which elements to skip? 
        # the max size of nums = 6
        # at each level lower must reduce search space but chosen element
        # should i check at each one if element is in subset?


        res = []

        def backtrack(permutation=[]):

            # base case:
            # size of permutations = size of nums
            if len(permutation) == len(nums):
                res.append(permutation.copy())
                return

            #choices
            for i,n in enumerate(nums):
                # contraint
                if n in permutation:
                    continue
                permutation.append(n)
                backtrack(permutation)
                permutation.pop()
        backtrack([])
        return res

            

