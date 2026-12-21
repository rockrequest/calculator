from Tokenizer import TokenType
from Operator import UnaryOperator, OPERATORS


class Validator:
    def __init__(self, token_list):
        self.token_list = token_list

    def validate(self):
        if not self.token_list:
            raise SyntaxError('Token list is empty')
        expecting_number = True
        tilda_seen = False
        for index in range(len(self.token_list)):
            token = self.token_list[index]
            if index > 0 and self.token_list[index-1].value in ("unary_minus","sign_minus"):
                if token.type not in (TokenType.NUMBER,TokenType.LEFT_PAREN) and token.value != "-":
                    raise SyntaxError(f'after a minus any operator instead of minus is not allowed:  {token.value}')
            if token.type == TokenType.NUMBER:
                if not expecting_number:
                    raise SyntaxError('Operator is expected')
                expecting_number = False
                tilda_seen = False
            elif token.type == TokenType.LEFT_PAREN:
                if not expecting_number:
                    raise SyntaxError('parenthesis is expected')
            elif token.type == TokenType.RIGHT_PAREN:
                if expecting_number:
                    raise SyntaxError('number is expected')
            elif token.value == "-" and expecting_number:
                token.value = self.choose_minus(index)
            elif token.value == "~":
                if not expecting_number:
                    raise SyntaxError("tilda needs to come before number")
                if tilda_seen:
                    raise SyntaxError("cant use tilda twice in a row")
                tilda_seen = True
            elif isinstance(OPERATORS[token.value],UnaryOperator):
                self.choose_unary(token,expecting_number)
            else:
                if expecting_number:
                    raise SyntaxError("number is expected")
                expecting_number = True
        if expecting_number:
            raise SyntaxError(f'number is expected after {token.value}')
        return self.token_list


    def choose_minus(self,index):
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
