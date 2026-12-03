class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums = sorted(nums)
        print(nums)
        res = []
        for i,n in enumerate(nums):
            if i > 0 and n == nums[i-1]:
                continue
            
            l = i+1
            r = len(nums)-1
            # print('n:',n," target:",target)
            while l < r:

                total = nums[l] + nums[r] + n
                # print('l:',nums[l],'r',nums[r],'add',add)
                if total == 0:
                    res.append([n,nums[l],nums[r]])
                    # print('added',res[n])
                    l+=1 #continue looking while ignoring repeats
                    while nums[l] == nums[l-1] and l < r:
                        l+=1
                        continue
                elif total < 0:
                    # print('shift l')
                    l+=1
                else:
                    # print('shift r')
                    r-=1
        
        return res
            
        