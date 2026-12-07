class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # fleet is one or more cars that are connected when reaching target
        # a car cannot overtake a car infron tof it thus,
        # if a car infront is slower the car behind will essentially merge with car infront
        # so they will travel at speed of lowest link

        # this allows us to then use a stack to represent fleets
        # case 1: no other cars in fleet counter
        # we add the car to the stack we create a fleet
        # case 2a: there is a car in stack we then check if curr car will
        # merge with that car before they reach the target if true we never add the car to stack
        # and the car ahead represents the fleet
        # case 2b: there is a car in stack but they dont become a stack after checking
        # we then add that car to the stack to represent a new fleet

        # the above cases repreat until list of cars exhausted, then number of fleets is len of stack

        # first we pair speed and postion for each car
        pairs = [[p,s] for p,s in zip(position,speed)]
        # sort them by decending order so closest cars to target appear first,
        # this allows us to only look behind us once to determine a fleet
        pairs = sorted(pairs, reverse=True)

        stack = []
        i = 0
        for p,s in pairs:
            dist = target - p
            t = dist / s
            # print('stack i=',i," : ",stack)
            # case 1:
            if not stack:
                stack.append([p,s,t])
                continue
            # case 2:
            if len(stack) >= 1:
                # print(stack, t)
                if stack[-1][2] < t:
                    stack.append([p,s,t])
            # i+=1
        
        return len(stack)
        