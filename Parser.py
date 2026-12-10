from Queue import Queue
from Stack import Stack
from Operator import Operator
class Parser:
    def __init__(self,text_to_parse:str):
        self.text_to_parse = text_to_parse
        self.queue = Queue()
        self.stack = Stack()
    def parse(self):
        self.queue = Queue()
        self.stack = Stack()
        for char in self.text_to_parse:
            if char.isdigit():
                self.queue.enqueue(char)
            elif(char == '('):
                self.stack.push(char)
            elif char in Operator.precedence_table:
                while(not self.stack.is_empty() and self.stack.top() != '(' and Operator.precedence_table[self.stack.top()] >= Operator.precedence_table[char]):
                    self.queue.enqueue(self.stack.pop())
                self.stack.push(char)
            elif(char == ')'):
                while not self.stack.is_empty() and self.stack.top() != '(':
                    self.queue.enqueue(self.stack.pop())
                if not self.stack.is_empty():
                    self.stack.pop()
        while not self.stack.is_empty():
            self.queue.enqueue(self.stack.pop())

        return self.queue

    def __str__(self):
        return str(self.parse())
