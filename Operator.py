
class Operator:
    precedence_table = {'+':1, '-':1, '*':2, '/':2, '^':3,'%':4,'$':5,'&':5,'@':5,'~':6,'!':6,'>':7}
    def __init__(self,expression:str = ""):
        self.expression = expression
        self.flag = False
    def operator(self, op, num2, num1):
        if op in self.precedence_table:
            if op == '+':
                return int(num1) + int(num2)
            elif op == '-':
                return int(num1 - num2)
            elif op == '*':
                return int(num1 * num2)
            elif op == '/':
                return int(num1 / num2)
            elif op == '^':
                return int(num1 ** num2)
            elif op == '%':
                return int(num1 % num2)
            elif op == '&':
                return int(num1) if int(num1) > int(num2) else int(num2)
            elif op == '@':
                return int(num1) if int(num1) < int(num2) else int(num2)
            elif op == '>':
                return int(num1) - int(num2)
            return None
        else:
            raise Exception("Operator not recognized")
    def calculates(self):
        opnd1 = ""
        opnd2 = ""
        op = ""
        for i in self.expression:
            if i not in Operator.precedence_table and not self.flag:
                opnd2 = opnd2 + i
            if i in self.precedence_table:
                op = i
                self.flag = True
            if i not in Operator.precedence_table and self.flag:
                opnd1 = opnd1 + i
        if opnd2.strip():
            num2 = int(opnd2)
        else:
            num2 = 0
        if opnd1.strip():
            num1 = int(opnd1)
        else:
            num1 = 0
        result = self.operator(op,num2, num1)
        return int(result)