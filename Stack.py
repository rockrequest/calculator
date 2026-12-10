class Stack:
    def __init__(self):
        self.stack = []
        self.position = 0
    def push(self, val):
        self.stack.append(val)
        self.position += 1
    def top(self):
        if self.is_empty():
            raise IndexError('Stack is empty')
        return self.stack[-1]
    def is_empty(self):
        return self.position == 0
    def pop(self):
        if self.is_empty():
            raise IndexError('Stack is empty')
        self.position -= 1
        return self.stack.pop()
    def __iter__(self):
        while not self.is_empty():
            yield self.dequeue()
