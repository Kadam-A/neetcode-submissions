class Solution:
    def hammingWeight(self, n: int) -> int:
        # 2 methods
        # use modulo to count remainder 1
        # use built in binary converter anc count's in string


        # string version

        binary = bin(n)[2:]
        counter = 0
        for bit in binary:
            if int(bit) == 1:
                counter+=1

        return counter