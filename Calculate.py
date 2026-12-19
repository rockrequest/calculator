from queue import Queue

from Stack import Stack
from Operator import Operator
from Queue import Queue


#מקבל ביטוי בינארי
class Calculate:
    def __init__(self, targil: Queue):
        self.targil = targil

    def calculate(self):
        s = Stack()
        while not self.targil.is_empty():
            item = self.targil.pop()
            if item.replace('.', '', 1).isdigit():
                if '.' in item:
                    num = float(item)
                    s.push(num)
                else:
                    num = int(item)
                    s.push(num)
            elif item in Operator.precedence_table:
                if not s.is_empty():
                    num2 = s.pop()
                else:
                    print(self.targil, "stack is empty")
                    raise Exception("invalid expression")
                if not s.is_empty():
                    num1 = s.pop()
                else:
                    print(self.targil, "stack is empty")
                    raise Exception("invalid expression")
                op = Operator()
                result = op.operator(item, num2, num1)
                print("calcs the 2 nums: ", result)
                s.push(result)
        if s.is_empty():
            raise Exception("Empty expression")
        final_result = s.pop()
        if not s.is_empty():
            raise Exception("cant calc")
        return final_result

    def __str__(self):
        return str(self.calculate())
