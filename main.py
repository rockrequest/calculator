from Calculate import Calculate
from Parser import Parser
def main():
    text2 = Parser("1-5")
    text3 = text2.parse()
    calculator = Calculate(text3)
    print(calculator)
main()