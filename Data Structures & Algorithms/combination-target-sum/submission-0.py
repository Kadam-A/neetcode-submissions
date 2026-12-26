class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        # choice: choose any num from nums repeated allowed
        # ill put my own contraint on choice where you can onlly repeat num
        # at current index so if at 2 can choose 2 or 5, but if at 5 cant choose 2 only 5 or 6
        # this will remove any duolicates

        # constraints:
        # no two combinations must be the same

        # goal:
        # find all subsets combos that sum to tareget

        # base cases:
        # 1. leaf node path sum = target : stop and add to result list
        # 2. sum < target: continue
        # 3. sum > target: stop
        # 4. subset duplicate found (not needed to check for specifically based on my traversal method)

        res = []

        

        def dfs(index, subset):

            # base cases
            if sum(subset) == target:
                res.append(subset.copy())
                return
            if sum(subset) > target:
                return

            # choice either take curr index again or next index
            # how do i ensure all nums can act as first index but at choices i only choose cur ror next?
            
            subset.append(nums[index])
            dfs(index, subset)

            subset.pop()
            if index+1 < len(nums):
                dfs(index+1,subset)
                # if index+1 < len(nums):
                #     subset.append(nums[index+1])
                #     dfs(index+1,subset)
            
        dfs(0,[])

        return res
        