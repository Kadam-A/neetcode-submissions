class MinStack:
    def __init__(self):
        self.stack = []
        self.mins = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.mins:
            self.mins.append(min(val,self.mins[-1]))
        else: 
            self.mins.append(val)
        

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
            self.mins.pop()
        
        

    def top(self) -> int:
        if self.stack:
            val = self.stack[-1] 
            return val

    def getMin(self) -> int:
        if self.stack:
            return self.mins[-1]
