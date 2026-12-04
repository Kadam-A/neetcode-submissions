class Solution:
    def countBits(self, n: int) -> List[int]:

        output = []
        for i in range(n+1):
            
            binary = bin(i)[2:]
            counter = 0
            for b in binary:
                if int(b) == 1:
                    counter+=1

            output.append(counter)
        
        return output