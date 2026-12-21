from queue import Queue
from sys import flags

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
            if isinstance(item, (int,float,str)):
                s.push(self.num_str_to_num(item))
            elif isinstance(item, BinaryOperator):
                num1 = s.pop()
                num2 = s.pop()
                result = item.calculate(num2, num1)
                s.push(result)
            elif isinstance(item, UnaryOperator):
                num1 = s.pop()
                result = item.calculate(num1)
                s.push(result)
            else:
                raise Exception("Invalid item", item)
        final_result = s.pop()
        return final_result

    def __str__(self):
        return str(self.calculate())

    def num_str_to_num(self, num):
        if '.' in num:
            return float(num)
        return float(num)