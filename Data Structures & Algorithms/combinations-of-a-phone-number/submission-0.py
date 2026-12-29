class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mapping = {}
        mapping[2] = ['a','b','c']
        mapping[3] = ['d','e','f']
        mapping[4] = ['g','h','i']
        mapping[5] = ['j','k','l']
        mapping[6] = ['m','n','o']
        mapping[7] = ['p','q','r','s']
        mapping[8] = ['t','u','v']
        mapping[9] = ['w','x','y','z']

        res = []
        if not digits:
            return res

        def backtrack(combo,i):

            # basecase
            if len(combo) == len(digits):
                res.append(combo[:])
                return
        
            # choices
            vals = mapping[int(digits[i])]
            for v in vals:
                combo += v
                backtrack(combo,i+1)
                combo = combo[:-1]

        backtrack('',0)
        return res
