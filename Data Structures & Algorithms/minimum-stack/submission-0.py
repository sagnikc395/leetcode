class MinStack:

    def __init__(self):
        self.stack = []
        # min stack will push value when a value is less than or equal to the current minimum so that we can retrieve in O(1) time 
        self.min_stack =[]
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
        

    def pop(self) -> None:
        # pop from the min stack instead
        if self.stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()
        

    def top(self) -> int:
        return self.stack[-1]


    def getMin(self) -> int:
        return self.min_stack[-1]

        
