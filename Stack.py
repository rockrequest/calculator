# מחלקת מחסנית, עוזרת בחישוב parser שממיר מביטוי רגיל לpostfix
# בנוסף עוזרת לחישוב ביטוי postfix בעזרת האלגורתים שבחרתי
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

    def __str__(self):
        return "".join(str(item) for item in self.stack)
