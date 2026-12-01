class Solution:

    def encode(self, strs: List[str]) -> str:
        # each word will be prefixed by length of word and #
        # length of word to know when to break in decode
        # and # after legnth so we can accoutn for longer
        # lengths like 2 digit or 3 digit words

        res = ""

        for s in strs:
            res += str(len(s)) + '#' + s

        print('res',res)
        return res

    def decode(self, s: str) -> List[str]:

        # need pointer for positioning and result arr
        res, i = [], 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j+=1
            length = int(s[i:j])
            res.append(s[j+1:j+1+length])
            i = j+1+length

        return res