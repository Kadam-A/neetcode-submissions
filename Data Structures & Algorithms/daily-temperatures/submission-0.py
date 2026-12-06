class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # immediate next day hotter = 1
        # no hotter day after = 0
        # monotonic stack type of problem
        # an item in the stack will be temp,index in temperature list
        # 2 cases of what can occur:
        # case 1: nothing in stack smaller than curr element to be put in
        # just put element straight into stack with index
        # case 2: element(s) in stack smaller than curr element
        # for every eleemtn popped we will determine diffference btween curr element index
        # and that eleemnts index and put the differenfce inresult array using popped elemt index
        # continue until no element smaller then curr elemetn then add to stack
        # stack alwaus hold elemetns in ascending order smallest out first

        # edge case if elements left in stack after iteratin gthrou all temps
        # then those elements have no day hotter => put zero fo reach index
        stack = []
        res = [0] * len(temperatures)
        for i,t in enumerate(temperatures):
            # edge case empty stack:
            if not stack:
                stack.append((t,i))
            elif t < stack[-1][0]: # case 1:
                stack.append((t,i))
            else: # case 2:
                while (t > stack[-1][0]):
                    val = stack.pop()
                    dist = i - val[1]
                    res[val[1]] = dist
                    if not stack:
                        break
                stack.append((t,i))
        # edge case
        while stack:
            res[stack.pop()[1]] = 0

        return res



        