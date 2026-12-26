class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # choice: choose any number from candidates, as long as is wassnt already picked in subset
        #- can use a for loop/ index ing to maybe handle that

        # constraint: each subset must be unique and cannto repeat take from candidates

        # goal, find all such combinates that sum to target:



        res = []
        candidates = sorted(candidates)

        def dive(index, subset):

            # base case:
            if sum(subset) == target:
                res.append(subset.copy())
            if sum(subset) > target:
                return


            # choices
            for i in range(index,len(candidates)):
                
                if i > index and candidates[i] == candidates[i-1] :
                    continue
                subset.append(candidates[i])
                dive(i+1, subset)
                subset.pop()
                # dive(i+1, subset)
                

        
        dive(0,[])
        return res