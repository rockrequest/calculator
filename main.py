from Calculate import Calculate
from Parser import Parser
def main():
    text2 = Parser("(5*4+3*2)-1")
    print(text2)
    calculator = Calculate(text2)
    print(calculator)
main()