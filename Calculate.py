from Stack import Stack
#מקבל ביטוי בינארי
class Calculate:
    def __init__(self,targil:str):
        self.targil = targil
    def pop_number(self,s:Stack):
        num = float(
    def calculate(self):
        s = Stack()
        self.targil.strip()
        for char in self.targil:
            if char != ')':
                s.push(char)
            else:
                opnd2 = int(s.pop())
                while s.top().isdigit():
                    opnd2 = opnd2 + int(s.pop())*10
                op = s.pop()
                opnd1 = int(s.pop())
                while s.top().isdigit():
                    opnd1 = opnd1 + int(s.pop())*10
                s.pop()
                if op == '+':
                    result = opnd1 + opnd2
                elif op == '-':
                    result = opnd1 - opnd2
                elif op == '*':
                    result = opnd1 * opnd2
                elif op == '/':
                    result = opnd1 / opnd2
                s.push(result)

        final_result = s.pop()
        if not s.isEmpty():
            return "error"
        else:
            return final_result
    def __str__(self):
        return str(self.calculate())