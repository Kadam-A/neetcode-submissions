class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            bit = (n>>i) & 1
            # print('bit:',bin(bit))
            # print('pos shift:',bin(pos<<shift), shift)
            res |= (bit<<31-i)
            

            # print('res:', bin(res))
            
        print(bin(n))
        print(bin(res))
        return res
        