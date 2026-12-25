class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        # sort the given list 
        # then have one pointer go from right to left, then use th rest of bounds to find 2 sum


        nums = sorted(nums)
        trips = []
        for i,n in enumerate(nums):
            #left to right and use rest of bounds to find n + a + b = 0

            # find two sum sorted:
            l = i + 1
            r = len(nums)-1
            if i > 0 and n == nums[i-1]:
                continue
            # count = 0
            while l < r:
                # print(n,nums[l],nums[r],'sum:',n + nums[l] + nums[r],'count:',count)
                if n + nums[l] + nums[r] == 0:
                    trips.append([n, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif n + nums[l] + nums[r] > 0:
                    r-=1
                else:
                    l+=1
            

        return trips
        