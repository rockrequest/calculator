from Stack import Stack
from Operator import Operator,BinaryOperator,UnaryOperator
from Queue import Queue

#מחלקה האחראית על חישוב הביטוי מסוג postfix
class Calculate:
    def __init__(self, targil: Queue):
        self.targil = targil

    def calculate(self):
        s = Stack()
        while not self.targil.is_empty(): #עובר על כל הביטוי תור
            item = self.targil.pop()
            if isinstance(item,(int,float,str)): #בודק אם מספר (כל השאר אופרטורים בשלב הזה) אם כן דוחף למחסנית את המספר
                s.push(float(item))
            elif isinstance(item, BinaryOperator): #אם האופרטור בינארי הוא שולף 2 מספרים מהמחסנית
                num2 = s.pop()
                num1 = s.pop()
                #הפוכים כי קודם שולפים את המספר השני בpop ואז את הראשון
                result = item.calculate(num1, num2)
                if abs(result) == float("inf"):
                    raise OverflowError("result too big")
                s.push(result)
            elif isinstance(item, UnaryOperator): #אם האופרטור אונארי הוא שולף מספר אחד מהמחסנית
                num1 = s.pop()
                result = item.calculate(num1)
                if abs(result) == float("inf"):
                    raise OverflowError("result too big")
                s.push(result)
            else:
                raise Exception("Invalid item", item) #אם גם לא אופרטור יש בעיה בקלט שcalculate קיבל
        final_result = s.pop() #האיבר האחרון שנשאר במחסנית הוא האיבר הסופי
        return final_result

    def __str__(self):
        return str(self.calculate())
