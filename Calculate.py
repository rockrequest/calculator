from Stack import Stack
from Operator import Operator
#מקבל ביטוי בינארי
class Calculate:
    def __init__(self,targil:str):
        self.targil = targil
    def calculate(self):
        s = Stack()
        for char in self.targil:
            if char.isdigit():
                s.push(int(char))
            elif char in Operator.precedence_table:
                num2 = s.pop()
                num1 = s.pop()
                op = Operator()
                result = op.operator(char,num1,num2)
                print("this is of calculate: " , result)
                s.push(result)
        final_result = s.pop()
        if(not s.is_empty()):
            raise Exception("cant calculate")
        return final_result
    def __str__(self):
        return str(self.calculate())