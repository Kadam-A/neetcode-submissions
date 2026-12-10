class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # so in theory i dont have to actually
        # choose which chars to change its more so a buffer
        # so my window is lenient upto k elements
        # thus instead of changing window size i can just
        # increase it as long as buffer holds?
        # AAABABBCDBBBB
        # 6 A's 5 B's 8 B's
        # how can i ensure i see all thse
        # i dont even need to know the letter exactly
        # i jsut need to ensure i get mac length

        # so i need to have a way to know if window is valid
        # so if i move r pointer and its under buffer 
        # then keep lenght of substring:
        # else i moved r and buffer broken (invalid now)
        # must move left until valid, then repeat
        # in thsi method we will see all valid windows


        # use hashmap to check if valid
        # hold char and number? that way can calc ?
        window = defaultdict(int)
        max_rep = 0
        l = 0
        for r in range(len(s)):
            window[s[r]]+=1
            # must check if valid
            buffer = (r-l+1) - max(window.values())
            while buffer > k:
                window[s[l]]-=1
                l+=1
                buffer = (r-l+1) - max(window.values())
            max_rep = max(max_rep,r-l+1)
        return max_rep



        