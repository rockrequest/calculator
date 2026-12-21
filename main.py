from Calculate import Calculate
from Parser import Parser
from Tokenizer import Tokenizer
from Validator import Validator


def main():
    while True:
        try:
            text = input("Enter a targil: ")
            tokens = Tokenizer(text).tokenize()
            validates = Validator(tokens).validate()
            text2 = Parser(validates).parse()
            calculate = Calculate(text2).calculate()
            print(calculate)
        except (SyntaxError, ValueError, ZeroDivisionError, OverflowError) as e:
            print("error:" , e)


main()
