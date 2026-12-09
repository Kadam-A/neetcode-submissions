class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # since they mention no duplicates 
        # using a hashmap/set immediately comes to mind 
        # and a continuous substring inclines me to want
        # to use a sliding window algorithm

        # firstly we will use a hashset as
        # the way of determining if a new element added to
        # substring is a duplicate or not
        # left pointer will determine start of substring
        # right pointer will grow as long as no dupllciates found
        # if a duplicate is found we move the left pointer until the duplicate element is removed from the left.
        # we will use a maxSubstring var to hold the lenght of
        # each substring this will allow us once r len(s)
        # we have seen all valid substring elnghts

        if len(s) <= 1:
            return len(s)
        
        l = 0
        r = l+1
        bank = set()
        bank.add(s[l])
        max_sub = len(bank)

        while r < len(s):

            if s[r] in bank:

                # continuously shrink window and remove from bank until duplicate element reached
                while s[l] != s[r]:
                    bank.remove(s[l])
                    l+=1
                # at index of prev dup element
                l+=1 #index infront of prev dup
                # we dont need to remove dup element bcs r pointer hits it at s[r] so we would need it anyways
            else:
                bank.add(s[r])
                max_sub = max(max_sub,len(bank))

            r+=1
        return max_sub

            




        