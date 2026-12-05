class Solution:

    def encode(self, strs: List[str]) -> str:
        # before each word there will be a code 
        # the code will be a number of how long the word will be, and then a # will follow to know where to seprate the word form the number/size of th eupcoming word, this will chain and allow us to never lose track of the code even if we see similar codes in the words themselves

        code = ""

        for s in strs:
            code += str(len(s)) + '#' + s
        # print(code)
        return code

    def decode(self, s: str) -> List[str]:

        decoding = []

        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j+=1
            length = int(s[i:j])
            i = j
            word = s[i+1:i+length+1]
            decoding.append(word)
            i = i+length+1


        return decoding