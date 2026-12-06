class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        def solve(a: int,operator: str,b: int):
            match operator:
                case '*':
                    return a * b
                case '/':
                    return int(a / b)
                case '+':
                    return a + b
                case '-':
                    return a - b


        # python truncates towards -inf so must use int(/) instead of //

        '''
        1 2 + 3 * 4 -
        '''
        # on the stack we will hold operands from tokens as well as evey result will be put back on stack
        # we continue putting operands onto stack until we hit operator
        # then we pop off stack 2 elements for each operator and repeat this
        operators = {'+','-','/','*'}
        stack = []
        for t in tokens:
            if t not in operators:
                stack.append(int(t))
            else:
                right = stack.pop()
                left = stack.pop()
                result = solve(left,t,right)
                stack.append(result)
        
        return stack.pop()


        