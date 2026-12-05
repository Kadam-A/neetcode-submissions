class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # create a left prefix product & right prefic product
        # this allows us to see the products to teh right and
        # left from a chosen element excluding it w/ O(1) lookup

        left = [0] * (len(nums)+1)
        left[0] = 1 #padding to allow prdocut from first element
        prod = 1
        for i,n in enumerate(nums):
            left[i+1] = left[i] * n

        # print('left:',left)

        right = [0] * (len(nums)+1)
        right[len(nums)]=1 # padding for same reason as above
        for i in range(len(nums)-1,-1,-1):
            right[i] = right[i+1] * nums[i]

        # print('right',right)

        # so now that they are constructed the product excluding any element i, would be the product of right[i+1] and left[i-1] since they both at that position hold the cumulitve product in that direction
        output = [0] * len(nums)
        for i,n in enumerate(nums):
            output[i] = left[i] * right[i+1]

        return output

            