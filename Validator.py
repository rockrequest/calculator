from Tokenizer import TokenType
from Operator import UnaryOperator, OPERATORS

#מחלקת אימות, בודקת שהביטוי שהמשתמש הכניס הוא תקין לפי כל מני תנאים
#בנוסף מחליפה את סוג המינוס לפי תנאים מסויימים, לפי 3 סוגי מינוס
class Validator:
    def __init__(self, token_list):
        self.token_list = token_list

    def validate(self):
        if not self.token_list:
            raise SyntaxError('Token list is empty')
        expecting_number = True # תכונה שנועדה לבדוק שבין 2 מספרים שונים מופיע לפחות אופרטור, או שבין אופרטור צריך להיות מספר (תלוי בסוג אופרטור)
        tilda_seen = False #תכונה שנועדה לבדוק האם בביטוי אופרטורים שלפני מספר מסויים לא הופיע כבר ~
        for index in range(len(self.token_list)):
            token = self.token_list[index]
            if index > 0 and self.token_list[index-1].value in ("unary_minus","sign_minus"): #הבדיקה הזאת נועדת לבדוק שלא יהיה מצב בו אחרי מינוס סימן או אונארי יופיע אופרטור מסויים
                if token.type not in (TokenType.NUMBER,TokenType.LEFT_PAREN) and token.value != "-":
                    raise SyntaxError(f'after a minus any operator instead of minus is not allowed:  {token.value}')
            if token.type == TokenType.NUMBER: #אם מספר ולא מצפים למספר מקפיץ שצריך operator
                if not expecting_number:
                    raise SyntaxError('Operator is expected')
                expecting_number = False
                tilda_seen = False
            elif token.type == TokenType.LEFT_PAREN:
                if not expecting_number:
                    raise SyntaxError('operator is expected before (')
            elif token.type == TokenType.RIGHT_PAREN:
                if expecting_number:
                    raise SyntaxError('number is expected')
            elif token.value == "-" and expecting_number: #בדיקה איזה סוג מינוס זה צריך להיות בעזרת פונקציית עזר
                token.value = self.choose_minus(index)
            elif token.value == "~":
                if not expecting_number: #לא יכול להופיע טילדה לא לפני מספר (יכול להופיע לפני כמה אופרטורים אונאריים שמאליים שנצמדים למספר)
                    raise SyntaxError("tilda needs to come before number")
                if tilda_seen: #בודק שלא מופיע ~ פעמיים לפני מספר
                    raise SyntaxError("cant use tilda twice in a row")
                tilda_seen = True
            elif isinstance(OPERATORS[token.value],UnaryOperator): #בודק אם זה אופרטור מסוג אונארי ימני הוא שמאלי ובודק אם הוא מתאים באותו מקום
                self.choose_unary(token,expecting_number)
            else:
                if expecting_number:
                    raise SyntaxError("number is expected")
                expecting_number = True
        if expecting_number:
            raise SyntaxError(f'number is expected after {token.value}')
        return self.token_list


    def choose_minus(self,index): #הבדיקה עצמה, מסווג את הסוג מינוס
        if index == 0:
            return "unary_minus"
        prev = self.token_list[index-1]
        if prev.type == TokenType.LEFT_PAREN or prev.value == "unary_minus":
            return "unary_minus"
        return "sign_minus"

    def choose_unary(self,token,expecting_number):
        operator = OPERATORS[token.value]
        if operator.isLeftUnary and not expecting_number:
            raise SyntaxError(f"number is expected after {token.value}")
        if not operator.isLeftUnary and expecting_number:
            raise SyntaxError(f"number is expected before {token.value}")
