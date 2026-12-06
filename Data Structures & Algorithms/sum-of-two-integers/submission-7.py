class Solution:
    def getSum(self, a: int, b: int) -> int:
        
        # since python has no fixed bit size for integrers and overflows
        # need a way to fix bit size in our case we'll use a mask

        mask = 0xffffffff #represents 32 1's
        carry = b
        sum_no_carry = a

        # then we will do the summastion using xor and & bitwise since they are equalivalent
        # we will first determine the sum wihtout carry for given a,b then determine the carry needed
        # and shift right by one so its in the corecy cary postion,
        # then we will repreat summation between the carry and noncarry and fi there are more acarry's
        # it will continue until no more carry exists
        # but because of negative integers it will cause overflow so we must only look at the first 32bit of b otherwise we willl continuously add and carry over

        while (mask&carry) > 0:
            print('start',bin(sum_no_carry), bin(carry))
            sum_no_carry, carry= sum_no_carry^carry, (sum_no_carry&carry)<<1
            print('end',bin(sum_no_carry),sum_no_carry, bin(carry),carry)
            print('mask',mask&sum_no_carry)
        return (mask&sum_no_carry) if carry.bit_length() > 32 else sum_no_carry