
class Operator:
    precedence_table = {'+':1, '-':1, '*':2, '/':2, '^':3,'%':4,'$':5,'&':5,'@':5,'~':6,'!':6}
    def __init__(self,expression:str):
        self.expression = expression

    def operator(self, op, num2, num1):
        if op in self.precedence_table:
            if (op == '+'):
                return num1 + num2
            elif (op == '-'):
                return num1 - num2
            elif (op == '*'):
                return num1 * num2
            elif (op == '/'):
                return num1 / num2
            elif (op == '^'):
                return num1 ** num2
            elif (op == '%'):
                return num1 % num2
            elif (op == '&'):
                return num1 if num1 > num2 else num2
            elif (op == '@'):
                return num1 if num1 > num2 else num2
        else:
            raise ("Operator not recognized")
    def calculates(self):
        for i in self.expression:
            flag = False
            if i not in Operator.precedence_table and not flag:
                opnd2 = opnd2 + i
            if i in self.precedence_table:
                op = i
                flag = True
            if i not in Operator.precedence_table and flag:
                opnd1 = opnd1 + i
        num2 = int(opnd2)
        num1 = int(opnd1)
        result = self.operator(op,num2, num1)
        return result