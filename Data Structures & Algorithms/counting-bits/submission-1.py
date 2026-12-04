class Solution:
    def countBits(self, n: int) -> List[int]:

        # use bit trick
        output = []
        for i in range(n+1):

            val = i
            counter = 0
            while val > 0:
                val = val&(val-1)
                counter+=1
            output.append(counter)
        return output