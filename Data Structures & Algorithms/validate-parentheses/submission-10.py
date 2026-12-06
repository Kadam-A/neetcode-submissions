class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            ')':'(',
            ']':'[',
            '}':'{'
        }
        # have a hashmap hold close and open key val pairs
        # so as we iteratate through each braket if its an open
        # bracket ill push to stack, then if close ill pop a bracket off stack
        # and get value of the of the open braket using the map, then compare if
        # the closing braket does not match witht he value from the stack after goign tru map return false
        # edge case could be stack being empty beofre string done would eb return false also
        # edge case could be stack still ahs elements after string done return false aslwell 

        #if all above passes then return true
        
        if len(s)%2 != 0:
            return False
        mem = []

        for b in s:
            if not b in pairs: #meaning open braket
                mem.append(b)
            else: #closing braket found
                if len(mem) == 0: # stack empty before input ended
                    return False
                if pairs[b] != mem.pop(): #invalid
                    return False
                #otherwise just consume
        
        if mem: #edge case that not all open brakets closed
            return False

        return True



        