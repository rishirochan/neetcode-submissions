class MinStack:

    def __init__(self):
        self.minstack = []        

    def push(self, val: int) -> None:
        min_so_far = val
        if self.minstack:
            min_so_far = min(val, self.minstack[-1][1])
        self.minstack.append((val, min_so_far))
        
    def pop(self) -> None:
        self.minstack.pop()

    def top(self) -> int:
        return self.minstack[-1][0]

    def getMin(self) -> int:
        return self.minstack[-1][1]
        
