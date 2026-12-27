class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        # choice: choose from a number from nums 
        # contraint: dont allow duplicate choices where each index can only be used once
        # goal : find all possible subsets

        # to prevent duplicates we will sort the given input
        nums = sorted(nums)
        res = []

        def backtrack(index, subset):

            # # basecase:
            # if index == len(nums):
            #     res.append(subset.copy())
            #     return
            res.append(subset.copy())
            # choices:
            # for i in range(index,nums):
            
            while index < len(nums):
                
                subset.append(nums[index])
                backtrack(index+1,subset)
                subset.pop()
                while index+1<len(nums) and nums[index] == nums[index+1]:
                    index+=1
                    # trying to avoid any paths where duplicate elemetns are since
                    # first occurance will find all possible subsets
                index+=1

        backtrack(0,[])
        return res

        