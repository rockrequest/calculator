from Stack import Stack
from Operator import Operator,BinaryOperator,UnaryOperator
from Queue import Queue


class Calculate:
    def __init__(self, targil: Queue):
        self.targil = targil

    def calculate(self):
        s = Stack()
        while not self.targil.is_empty():
            item = self.targil.pop()
            if isinstance(item,(int,float,str)):
                s.push(float(item))
            elif isinstance(item, BinaryOperator):
                num2 = s.pop()
                num1 = s.pop()
                #הפוכים כי קודם שולפים את המספר השני בpop ואז את הראשון
                result = item.calculate(num1, num2)
                if abs(result) == float("inf"):
                    raise OverflowError("result too big")
                s.push(result)
            elif isinstance(item, UnaryOperator):
                num1 = s.pop()
                result = item.calculate(num1)
                if abs(result) == float("inf"):
                    raise OverflowError("result too big")
                s.push(result)
            else:
                raise Exception("Invalid item", item)
        final_result = s.pop()
        return final_result

    def __str__(self):
        return str(self.calculate())
