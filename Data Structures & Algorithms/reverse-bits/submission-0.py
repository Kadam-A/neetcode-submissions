class Solution:
    def reverseBits(self, n: int) -> int:
        binary = bin(n)[2:]
        output = [0] *32
        r = len(binary) - 1
        for i in range(32):
            if r < 0:
                break
                
            output[i] = binary[r]
            r-=1
        return int(("".join(str(x) for x in output)), 2)

        