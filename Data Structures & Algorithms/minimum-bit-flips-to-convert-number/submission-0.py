class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:

        flips = 0

        #xor the 2 value adn count the number of 1 bits that will show how many flips are needed
        val = start^goal
        val = bin(val)[2:]
        print('val',val,type(val))
        for v in val:
            if v == '1':
                print(flips)
                flips+=1
                print(flips)

        return flips
