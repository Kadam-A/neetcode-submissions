class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1,2,8,48]
        # [48,48,24,6]

        # original:[1,2,4,6]
        # solution:[48,24,12,8]

        #==============

        #OR[-1,0,1,2,3]
        #LP[-1,0,0,0,0]
        #RP[0,0,6,6,3]
        #SO[0,-6,0,0,0]

        #==============
        size = len(nums)
        lp,rp,res = [0]*(size+1),[0]*(size+1),[0]*size

        # padding
        lp[0] = 1
        rp[size] = 1

        # construction left prefix prod array
        for i,n in enumerate(nums):
            lp[i+1] = lp[i] * n
        # print('lp:',lp)

        for i in range(size-1,-1,-1):
            rp[i] = rp[i+1] * nums[i]
        # print('rp',rp)


        for i in range(size):
            res[i] = lp[i]*rp[i+1]
        # print(res)

        return res