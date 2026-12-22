from Stack import Stack
from Operator import BinaryOperator, UnaryOperator
from Queue import Queue

# מחלקה האחראית על חישוב הביטוי מסוג postfix


class Calculate:
    def __init__(self, targil: Queue):
        self.targil = targil

    def calculate(self):
        s = Stack()
        # עובר על כל הביטוי תור
        while not self.targil.is_empty():
            item = self.targil.pop()
            # בודק אם מספר
            # (כל השאר אופרטורים בשלב הזה) אם כן דוחף למחסנית את המספר
            if isinstance(item, (int, float, str)):
                s.push(float(item))
            # אם האופרטור בינארי הוא שולף 2 מספרים מהמחסנית
            elif isinstance(item, BinaryOperator):
                num2 = s.pop()
                num1 = s.pop()
                # הפוכים כי קודם שולפים את המספר השני בpop ואז את הראשון
                result = item.calculate(num1, num2)
                if abs(result) == float("inf"):
                    raise OverflowError("result too big")
                s.push(result)
                # אם האופרטור אונארי הוא שולף מספר אחד מהמחסנית
            elif isinstance(item, UnaryOperator):
                num1 = s.pop()
                result = item.calculate(num1)
                if abs(result) == float("inf"):
                    raise OverflowError("result too big")
                s.push(result)
            else:
                # אם גם לא אופרטור יש בעיה בקלט שcalculate קיבל
                raise Exception("Invalid item", item)
        # האיבר האחרון שנשאר במחסנית הוא האיבר הסופי
        final_result = s.pop()
        return final_result

    def __str__(self):
        return str(self.calculate())
