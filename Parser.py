from Queue import Queue
from Stack import Stack
from Operator import Operator
class Parser:
    def __init__(self,text_to_parse:str):
        self.text_to_parse = text_to_parse
        self.queue = Queue()
        self.stack = Stack()
        self.minus_flag = True
    def parse(self):
        self.queue = Queue()
        self.stack = Stack()
        for char in self.text_to_parse:
            #אם מספר דוחף לתוך התור
            if char.isdigit():
                self.queue.enqueue(char)
                self.minus_flag = False
            #אם זה סוגר שמאלי דוחף אותו למחסנית
            elif(char == '('):
                self.stack.push(char)
                self.minus_flag = False
            #אם נמצא באופרטורים וגם לא היה אופרטור לפני
            elif char in Operator.precedence_table and self.minus_flag == False:
                #כל עוד זה לא הסוגר השמאלי והמחסנית אינה ריקה, וגם האופרטור שבמחסנית קודם או שווה לאופרטור כרגע, שים את האופרטורים מהמחסנית בתור
                while(not self.stack.is_empty() and self.stack.top() != '(' and Operator.precedence_table[self.stack.top()] >= Operator.precedence_table[char]):
                    self.queue.enqueue(self.stack.pop())
                #שים את האופרטור במחסנית
                self.stack.push(char)
                #דגל המינוס נכון, עכשיו אפשרי שיהיה מינוס אונארי
                self.minus_flag = True
            elif char == '-' and self.minus_flag == True:
                pass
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
