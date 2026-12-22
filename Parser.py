from Queue import Queue
from Stack import Stack
from Operator import OPERATORS, BinaryOperator, UnaryOperator
from Tokenizer import TokenType
from Tokenizer import Token

# מקבל רשימה של טוקנים בסדר שהמשתמש הקליד,
# ומחזיר תור של הערכים מסודרים בpostfix


class Parser:
    def __init__(self, tokens_to_parse: list[Token]):
        self.tokens_to_parse = tokens_to_parse
        self.queue = Queue()
        self.stack = Stack()

    def parse(self):
        self.queue = Queue()
        self.stack = Stack()
        for token in self.tokens_to_parse:
            if token.type == TokenType.NUMBER:  # אם זה מספר פשוט דוחף לתור
                self.queue.enqueue(token.value)
            # אם זה סוגר שמאלי הוא דוחף אותו למחסנית
            elif token.type == TokenType.LEFT_PAREN:
                self.stack.push(token)
            # אם זה סוגר ימני הוא יכניס את כל מה שבמחסנית לתור עד שימצא
            # את הסוגר השמאלי, אם לא מוצא מחזיר הודעת שגיאה
            elif token.type == TokenType.RIGHT_PAREN:
                while (not self.stack.is_empty() and
                       self.stack.top().type != TokenType.LEFT_PAREN):
                    self.queue.enqueue(OPERATORS[self.stack.pop().value])
                if self.stack.is_empty():
                    raise SyntaxError("unclosed parenthesis")
                self.stack.pop()
            # אם לא אף אחד מהאפשרויות עד עכשיו,
            # בודק איזה סוג אופרטור זה ויכניס אותו בסדר לפי הסוג
            else:
                operator = OPERATORS[token.value]
                # אם זה אופרטור בינארי יכניס אותו למחסנית אחרי שיוציא
                # את כל האופרטורים שהקדימות שלהם גדולה או שווה לשלו
                if isinstance(operator, BinaryOperator):
                    self._pop_higher_or_equal(operator)
                    self.stack.push(token)
                # אם זה אופרטור אונארי שמאלי
                # פשוט ידחוף אותו למחסנית
                elif isinstance(operator, UnaryOperator):
                    if operator.isLeftUnary:
                        self.stack.push(token)
                    # אם זה אופרטור אונארי ימני הוא יכניס את כל האופרטורים
                    # שגדולים או שווים לו לתור ואז יכניס את עצמו לתור
                    else:
                        self._pop_higher_or_equal(operator)
                        self.queue.enqueue(operator)
        # יוציא את האופרטורים האחרונים שנשארו בסטאק אל התור,
        # ואם נשאר סוגר לא מטופל יזרוק שגיאה
        while not self.stack.is_empty():
            top = self.stack.pop()
            if top.type == TokenType.LEFT_PAREN:
                raise SyntaxError("unmatched ')'")
            self.queue.enqueue(OPERATORS[top.value])
        return self.queue

    # פעולת עזר שמקבלת אופרטור ובודקת אם הקדימות שלו
    # קטנה או שווה לאופרטור הבא במחסנית,
    # אם כן מכניסה אותו לתור וממשיכה עד שהוא ריק או שהקדימות שלו גדולה
    def _pop_higher_or_equal(self, operator):
        while (not self.stack.is_empty() and self.stack.top().type
               != TokenType.LEFT_PAREN and operator.precedence <=
               OPERATORS[self.stack.top().value].precedence):
            self.queue.enqueue(OPERATORS[self.stack.pop().value])

    def __str__(self):
        return str(self.parse())
