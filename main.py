from Calculate import Calculate
from Parser import Parser
from Tokenizer import Tokenizer
from Validator import Validator


def main():
    text = input("Enter a targil: ")
    tokens = Tokenizer(text).tokenize()
    validates = Validator(tokens).validate()
    text2 = Parser(validates).parse()
    calculator = Calculate(text2).calculate()
    print(calculator)


main()
