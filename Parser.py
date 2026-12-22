from Queue import Queue
from Stack import Stack
from Operator import OPERATORS, BinaryOperator, UnaryOperator
from Tokenizer import TokenType
from Tokenizer import Token


class Parser: #מקבל רשימה של טוקנים בסדר שהמשתמש הקליד, ומחזיר תור של הערכים מסודרים בpostfix
    def __init__(self, tokens_to_parse: list[Token]):
        self.tokens_to_parse = tokens_to_parse
        self.queue = Queue()
        self.stack = Stack()

    def parse(self):
        self.queue = Queue()
        self.stack = Stack()
        for token in self.tokens_to_parse:
            if token.type == TokenType.NUMBER: #אם זה מספר פשוט דוחף לתור
                self.queue.enqueue(token.value)
            elif token.type == TokenType.LEFT_PAREN: #אם זה סוגר שמאלי הוא דוחף אותו למחסנית
                self.stack.push(token)
            elif token.type == TokenType.RIGHT_PAREN: #אם זה סוגר ימני הוא יכניס את כל מה שבמחסנית לתור עד שימצא את הסוגר השמאלי, אם לא מוצא מחזיר הודעת שגיאה
                while not self.stack.is_empty() and self.stack.top().type != TokenType.LEFT_PAREN:
                    self.queue.enqueue(OPERATORS[self.stack.pop().value])
                if self.stack.is_empty():
                    raise SyntaxError("unclosed parenthesis")
                self.stack.pop()
            else: #אם לא אף אחד מהאפשרויות עד עכשיו, בודק איזה סוג אופרטור זה ויכניס אותו בסדר לפי הסוג
                operator = OPERATORS[token.value]
                if isinstance(operator, BinaryOperator): #אם זה אופרטור בינארי יכניס אותו למחסנית אחרי שיוציא את כל האופרטורים שהקדימות שלהם גדולה או שווה לשלו
                    self._pop_higher_or_equal(operator)
                    self.stack.push(token)
                elif isinstance(operator, UnaryOperator):
                    if operator.isLeftUnary: #אם זה אופרטור אונארי שמאלי פשוט ידחוף אותו למחסנית
                        self.stack.push(token)
                    else:
                        self._pop_higher_or_equal(operator) #אם זה אופרטור אונארי ימני הוא יכניס את כל האופרטורים שגדולים או שווים לו לתור ואז יכניס את עצמו לתור
                        self.queue.enqueue(operator)
        while not self.stack.is_empty(): #יוציא את האופרטורים האחרונים שנשארו בסטאק אל התור, ואם נשאר סוגר לא מטופל יזרוק שגיאה
            top = self.stack.pop()
            if top.type == TokenType.LEFT_PAREN:
                raise SyntaxError("unmatched ')'")
            self.queue.enqueue(OPERATORS[top.value])
        return self.queue

    def _pop_higher_or_equal(self, operator): #פעולת עזר שמקבלת אופרטור ובודקת אם הקדימות שלו קטנה או שווה לאופרטור הבא במחסנית, אם כן מכניסה אותו לתור וממשיכה עד שהוא ריק או שהקדימות שלו גדולה
        while not self.stack.is_empty() and self.stack.top().type != TokenType.LEFT_PAREN and operator.precedence <= OPERATORS[self.stack.top().value].precedence:
            self.queue.enqueue(OPERATORS[self.stack.pop().value])

    def __str__(self):
        return str(self.parse())
