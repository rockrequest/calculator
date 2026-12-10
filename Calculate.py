from Stack import Stack
from Queue import Queue
from Operator import Operator
#מקבל ביטוי בינארי
class Calculate:
    def __init__(self,targil:str):
        self.targil = targil
    def calculate(self):
        s = Stack()
        for char in self.targil:
        #     if char != ')':
        #         s.push(char)
        #     else:
        #         opnd2 = self.pop_number(s)
        #         op = s.pop()
        #         opnd1 = self.pop_number(s)
        #         s.pop()
        #         if op == '+':
        #             result = opnd1 + opnd2
        #         elif op == '-':
        #             result = opnd1 - opnd2
        #         elif op == '*':
        #             result = opnd1 * opnd2
        #         elif op == '/':
        #             result = opnd1 / opnd2
        #         s.push(result)
        #
        # final_result = s.pop()
        # if not s.isEmpty():
        #     return "error"
        # else:
        #     return final_result
            if(char.isdigit()):
                s.push(char)
            elif(char in Operator.precedence_table):
                expression = ""
                num2 = s.pop()
                num1 = s.pop()
                expression = num2 + char + num1
                result = Operator.calculates(expression)
                s.push(result)
        final_result = s.pop()
        if(not s.is_empty()):
            raise("cant calculate")
        return final_result
    def __str__(self):
        return str(self.calculate())