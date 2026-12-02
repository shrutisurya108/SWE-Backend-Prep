class MyQueue:

    def __init__(self):
        self.s1 = []        # These 2 lists serve as the queue implementation
        self.s2 = []

    def push(self, x: int) -> None: # This operation takes O(1) time
        self.s1.append(x)           # Simulates stack and queue behaviour of adding the item at the last

    def _shift(self):
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())

    def pop(self) -> int:           # This operation takes O(n) time, implements queue behaviour
        self._shift()
        return self.s2.pop()

    def peek(self) -> int:         # This operation takes O(n) time, implements queue behaviour
        self._shift()
        return self.s2[-1]

    def empty(self) -> bool:     # This operation takes O(1) time
        return not self.s1 and not self.s2

# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()