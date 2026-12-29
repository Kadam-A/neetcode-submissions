class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # choice: choose a palindrome from s
        # constraint: must be a valid palindrome
        # goal: find all possible palindrome partitions

        # each traversal we try different paths of valid palindrome
        # so we only traverse valid palinedromes

        res = []

        def is_palindrome(s):
            l = 0
            r = len(s)-1
            while l < r:
                if s[l] != s[r]:
                    return False
                l+=1
                r-=1
            return True


        def backtrack(partition,index):

            # base case:
            if index == len(s):
                res.append(partition[:])
                return

            # choices
            # try diff subsets of s for diff paths
            # try to take subset and check if palindrome
            for i in range(index,len(s)):
                # print('partition:',s[index:i+1])
                if (is_palindrome(s[index:i+1])):
                    partition.append(s[index:i+1])
                    backtrack(partition,i+1)
                    partition.pop()
        
        backtrack([],0)
        return res
        