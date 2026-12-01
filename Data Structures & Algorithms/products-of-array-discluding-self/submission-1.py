class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # multiply all elements then divide by num in original array postion to get produt of arr except curr entry
        product = 1
        zero_counter = 0
        for n in nums:
            if n == 0:
                zero_counter += 1
                continue
            product *= n

        res = [0]*len(nums)
        # case 1:
        if zero_counter >= 2:
            return res
        #case 2
        elif zero_counter == 1:
            for i in range(len(nums)):
                if nums[i] == 0:
                    res[i] = product
            return res

        # case 3:
        for i in range(len(nums)):
            res[i] = product // nums[i]
        return res
        