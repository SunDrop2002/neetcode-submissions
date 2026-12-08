class MinStack:

    def __init__(self):
        self.minVal = []
        self.stack = []
    

        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.stack) == 1:  
            self.minVal.append(val)
        elif  len(self.minVal) > 0 and self.minVal[-1] >= val :
            self.minVal.append(val)    
        

    def pop(self) -> None:
        if len(self.stack) > 0 and len(self.minVal) > 0:
            if self.stack[-1] == self.minVal[-1]:
                self.minVal.pop()
            self.stack.pop()

    def top(self) -> int:
        if len(self.stack) < 1 :
            return 0
        return self.stack[-1]

    def getMin(self) -> int:
        if len(self.minVal) == 0 :
            return 0
        return self.minVal[-1]
