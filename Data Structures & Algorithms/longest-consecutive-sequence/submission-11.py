class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        # since its required O(n) we cannot sort
        # we will use hashmap or a set
        # iterte through entire list add elements to set
        # then i iterate through each element in 
        # set and lookup if any element smaller or larger
        # if true keep if not remove from set do this fo rall elemnts then return lenght of set (wil be O(2n)=>O(n)) => worst case could increase if alot of chaining in set

        if len(nums) == 0:
            return 0

        num_set = set()
        for n in nums:
            num_set.add(n)


        longest_chain = 1
        for n in num_set:
            if n-1 not in num_set:
                curr_chain = 1
                while True:
                    if n+1 in num_set:
                        n+=1
                        curr_chain+=1
                        # print('next',s)
                    else:
                        # print('end',s)
                        # print('curr_chain length:',curr_chain)
                        break
                longest_chain = max(longest_chain,curr_chain)

        return longest_chain
       

    




        