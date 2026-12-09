class MinStack:
    # need to update mins in O(1) as we add/remove items from the stack
    def __init__(self):
        self.stack_main = []
        self.stack_min = []

    def push(self, val: int) -> None:
        self.stack_main.append(val)
        if len(self.stack_min) == 0:
            self.stack_min.append(val)
        elif val <= self.stack_min[-1]:
            self.stack_min.append(val)


    def pop(self) -> None:
        val = self.stack_main.pop()
        if val == self.stack_min[-1]:
            self.stack_min.pop()

    def top(self) -> int:
        return self.stack_main[-1]

    def getMin(self) -> int:
        return self.stack_min[-1]
        
