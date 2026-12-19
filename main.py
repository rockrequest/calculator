from Calculate import Calculate
from Parser import Parser


def main():
    text = input("Enter a targil: ")
    text2 = Parser(text)
    text3 = text2.parse()
    calculator = Calculate(text2.parse())
    print(calculator)


main()
