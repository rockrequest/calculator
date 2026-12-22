from Operator import OPERATORS
from enum import Enum

# מחלקה שמסווגת כל סוג שיכול להיות לטוקן תקין


class TokenType(Enum):
    NUMBER = 1
    OPERATOR = 2
    LEFT_PAREN = 3
    RIGHT_PAREN = 4

# אובייקט מסוג טוקן שמחזיק סוג, ערך, ומיקום בביטוי שהמשתמש מחזיק


class Token:
    def __init__(self, type, value, position):
        self.type = type
        self.value = value
        self.position = position

    def __repr__(self):
        return f"Token({self.type}, {self.value}, {self.position})"

# המחלקה שאחראית על חילוק הביטוי לטוקנים


class Tokenizer:
    def __init__(self, expression):
        self.expression = expression
        self.position = 0
    # הפעולה שאחראית על חילוק הביטוי לטוקנים

    def tokenize(self):
        # רשימת הטוקנים
        tokens = []
        while self.position < len(self.expression):
            char = self.expression[self.position]
            if char.isspace():  # מדלגים על רווח
                self.position += 1
            elif char.isdigit() or char == ".":
                # אם זה מספר או נקודה לא ישר מוסיפים אותו כי עוברים על הביטוי
                # לפי מיקום אז כדי לקלוט מספרים רב ספרתיים נשתמש בפעולת עזר
                tokens.append(self._add_number())
            elif char == "(":
                tokens.append(Token(TokenType.LEFT_PAREN, char, self.position))
                self.position += 1
            elif char == ")":
                tokens.append(
                    Token(TokenType.RIGHT_PAREN, char, self.position))
                self.position += 1
            elif char in OPERATORS:
                tokens.append(Token(TokenType.OPERATOR, char, self.position))
                self.position += 1
            else:
                raise SyntaxError(f"error: , {char}, {self.position}")
        return tokens

    # פעולת העזר שמוסיפה מספר לביטוי str עד שבודקת ורואה שזה לא מספר,
    # אחר כך מוסיפה את המספר

    def _add_number(self):
        start = self.position
        while (self.position < len(self.expression) and
               self._check_if_number(self.expression[self.position])):
            self.position += 1
        number_text = self.expression[start:self.position]
        if number_text.count(".") > 1 or number_text == ".":
            raise SyntaxError(
                f"double points or no number in position: {self.position}")
        return Token(TokenType.NUMBER, number_text, start)

    def _check_if_number(self, char):  # פעולה שבודקת אם הטוקן הוא מספר
        return char.isdigit() or char == "."

    def print_tokens(self):
        print(self.tokenize())
