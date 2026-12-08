class Solution:
    def findMin(self, nums: List[int]) -> int:
        # since the nums array holds the property of all elements are unique
        # as well as this method of rotation means there will be at most 2 
        # broken parts of array that are in ascending order
        # we will use binary search and then compare l and r to determine
        # if we are in correct part of array thus shrinking search allowing
        # us to not miss the smallest element

        l = 0
        r = len(nums)-1
        count=0
        while l < r and count <10: #boundary binary search (looking for a min)
            mid = l + (r - l) // 2
            if nums[mid] <= nums[r]: # valid criteria
                r = mid
            else: #invalid criteria l > mid
                l = mid+1 # correcting search space
            count+=1
        
        return nums[l]
        