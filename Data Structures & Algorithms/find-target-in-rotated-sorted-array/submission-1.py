class Solution:
    def search(self, nums: List[int], target: int) -> int:

        # 1.find valid ascending interval
        # 2. onyl look for target wihtin those intervals

        l = 0
        r = len(nums)-1
        
        while l <= r:
            mid = l + (r-l) // 2
            # print('l:',nums[l],'r:',nums[r],'mid:',nums[mid])
            if nums[mid] == target:
                return mid
            if nums[l] <= nums[mid]:
                #look inside valid interval
                if  nums[l] <= target < nums[mid]:
                    r = mid-1 #make search space smaller
                else: # target not isndie this valid interval
                #change search space
                    l = mid+1
            elif nums[mid] <=  nums[r]:
                #look inside valid interval
                if  nums[mid] < target <= nums[r]:
                    l = mid+1 # maks esearch space smaller
                else:
                    r = mid-1#change search space

        return -1
