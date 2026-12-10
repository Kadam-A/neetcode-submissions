class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # basically check for an anagram substring
        # within s2.
        # so s1 is always the original
        # s2 is where we must look for anagram

        # can create a window hashmap then
        # use sliding window to look for match if
        # found we return True otherwise false
        # fixed size window since must be s1 length

        def create_rep(text) -> str:
            count = [0] * 26
            for t in text:
                count[ord(t)-ord('a')]+=1
            rep = ''
            for i in range(len(count)):
                if count[i] != 0:
                    rep += chr(i + ord('a')) + str(count[i])
            return rep

        def check_anagram(rep,text) -> bool:
            check = create_rep(text)
            if rep == check:
                return True
            else:
                return False

        if len(s1) > len(s2):
            return False

        rep = create_rep(s1)

        l = 0
        r = len(s1)-1
        print(l,r)
        while r < len(s2):
            is_valid = check_anagram(rep,s2[l:r+1])
            if not is_valid:
                l+=1
                r+=1
            else:
                return True
        return False

        