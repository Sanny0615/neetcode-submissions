class MinStack:

    def __init__(self):
        self.st=[]
        

    def push(self, val: int) -> None:
        if len(self.st)>= (3*(10**4)):
            return
        self.st.append(val)
        

    def pop(self) -> None:
        if self.st:
            self.st.pop()
        else:
            return

    def top(self) -> int:
        if self.st:
            return self.st[-1]
        

    def getMin(self) -> int:
        if self.st:
            return min(self.st)
        
