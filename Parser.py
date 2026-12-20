from Queue import Queue
from Stack import Stack
from Operator import Operator


class Parser:
    def __init__(self, text_to_parse: list):
        self.text_to_parse = text_to_parse
        self.queue = Queue()
        self.stack = Stack()
        self.minus_flag = True
        self.is_digit_flag = False

    def parse(self):
        self.queue = Queue()
        self.stack = Stack()
        num = ""
        for i in self.text_to_parse:
            if not (i.isdigit() or i == '.') and num != "":
                self.queue.enqueue(num)
                num = ""
            if i.isdigit() or i == '.':
                num = num + i
                self.minus_flag = False
            elif i == '(':
                self.stack.push(i)
                self.minus_flag = False
            elif i in Operator.precedence_table and self.minus_flag == False:
                #כל עוד זה לא הסוגר השמאלי והמחסנית אינה ריקה, וגם האופרטור שבמחסנית קודם או שווה לאופרטור כרגע, שים את האופרטורים מהמחסנית בתור
                while not self.stack.is_empty() and self.stack.top() != '(' and Operator.precedence_table[
                    self.stack.top()] >= Operator.precedence_table[i]:
                    self.queue.enqueue(self.stack.pop())
                self.stack.push(i)
                #דגל המינוס נכון, עכשיו אפשרי שיהיה מינוס אונארי
                self.minus_flag = True
            elif i == ')':
                while not self.stack.is_empty() and self.stack.top() != '(':
                    self.queue.enqueue(self.stack.pop())
                if not self.stack.is_empty():
                    self.stack.pop()
                else:
                    raise SyntaxError("fix your writing")
                self.minus_flag = False
        if num != "":
            self.queue.enqueue(num)
        while not self.stack.is_empty():
            top_op = self.stack.pop()
            if top_op == '(':
                raise SyntaxError("fix your writing unnecessary '('")
            self.queue.enqueue(top_op)
        return self.queue

    def __str__(self):
        return str(self.parse())
