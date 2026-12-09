class Stack:
    def __init__(self):
        self.stack = []
        self.position = 0
    def push(self, val):
        self.stack.append(val)
        self.position += 1
    def top(self):
        return self.stack[-1]
    def isEmpty(self):
        return self.position == 0
    def pop(self):
        if self.isEmpty():
            raise IndexError('Stack is empty')
        self.position -= 1
        return self.stack.pop()