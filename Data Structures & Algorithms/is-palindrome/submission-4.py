class Solution:
    def isPalindrome(self, s: str) -> bool:
        # since case insensitive then ill mak eall lowercase
        cand = s.lower()
        print(s)
        print(cand)

        
        l,r = 0,len(s)-1
        while l < r:

            if not cand[l].isalnum():
                l+=1
                continue
            
            if not cand[r].isalnum():
                r-=1
                continue
            
            if cand[l] != cand[r]:
                print('l:',cand[l],l,'r:',cand[r],r)
                return False
            l+=1
            r-=1

        return True
            
        