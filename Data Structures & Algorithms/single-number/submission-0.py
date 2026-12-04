class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # since question required O(1) space
        # this implies in place checking
        # XOR works for this since, when xor all 
        # elements in list all dupicates will cancel, out and only thwe unique element will remain at the end since xor returns 0 for matching bits and 1 for non matching thus the unique element will remain preserved since any alterations will be fixed once other duplicate found. a causes change in bit-. dup of a returns to original bit structure.

        unique = 0
        for n in nums:
            unique^=n
        
        return unique
        