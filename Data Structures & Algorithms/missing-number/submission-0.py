class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        # 000
        # 001
        # 010
        # 011
        xor = 0
        for n in range(len(nums)+1):
            xor^=n
            print('xor:',bin(xor)[2:],xor)
        print('out xor:',bin(xor)[2:],xor)
        for n in nums:
            xor^=n
            print('xor:',bin(xor)[2:],xor)
        
        return xor


        