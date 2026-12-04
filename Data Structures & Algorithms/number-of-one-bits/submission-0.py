class Solution:
    def hammingWeight(self, n: int) -> int:

        # 2 methods
        # use modulo to count remainder 1
        # use built in binary converter anc count's in string


        # modulo version
        counter = 0

        for i in range(n):
            if n == 0:
                break
            r = n%2
            n=n//2
            # print('r:',r,'n:',n)
            if r == 1:
                counter+=1
                # print(counter)
            
        
        return counter