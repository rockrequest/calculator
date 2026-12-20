from Queue import Queue
from Stack import Stack
from Operator import OPERATORS, BinaryOperator, UnaryOperator
from Tokenizer import TokenType
from Tokenizer import Token


class Parser:
    def __init__(self, tokens_to_parse: list[Token]):
        self.tokens_to_parse = tokens_to_parse
        self.queue = Queue()
        self.stack = Stack()

    def parse(self):
        self.queue = Queue()
        self.stack = Stack()
        for token in self.tokens_to_parse:
            if token.type == TokenType.NUMBER:
                self.queue.enqueue(token.value)
            elif token.type == TokenType.LEFT_PAREN:
                self.stack.push(token)
            elif token.type == TokenType.RIGHT_PAREN:
                while not self.stack.is_empty() and self.stack.top().type != TokenType.LEFT_PAREN:
                    self.queue.enqueue(OPERATORS[self.stack.pop().value])
                if self.stack.is_empty():
                    raise Exception("unclosed parenthesis")
                self.stack.pop()
            else:
                operator = OPERATORS[token.value]
                if isinstance(operator, BinaryOperator):
                    self.pop_higher_or_equal(operator)
                    self.stack.push(token)
                elif isinstance(operator, UnaryOperator):
                    if operator.isLeftUnary:
                        self.stack.push(token)
                    else:
                        self.pop_higher_or_equal(operator)
                        self.queue.enqueue(operator)
        while not self.stack.is_empty():
            top = self.stack.pop()
            if top.type == TokenType.LEFT_PAREN:
                raise Exception("unclosed parenthesis")
            self.queue.enqueue(OPERATORS[top.value])
        return self.queue

    def pop_higher_or_equal(self, operator):
        while (not self.stack.is_empty() and self.stack.top().type != TokenType.LEFT_PAREN and operator.precedence <=
               OPERATORS[self.stack.top().value].precedence):
            self.queue.enqueue(OPERATORS[self.stack.pop().value])

    def __str__(self):
        return str(self.parse())
