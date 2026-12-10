from Calculate import Calculate
from Parser import Parser
def main():
    text2 = Parser("5*4+2*7")
    print(text2)
    print(type(text2))
    text3 = str(text2)
    print(text3)
    calculator = Calculate(text3)
    print(calculator)
main()