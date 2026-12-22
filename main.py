from Calculate import Calculate
from Parser import Parser
from Tokenizer import Tokenizer
from Validator import Validator


def main():
    #יבקש תרגיל כל הזמן כולל פעמים שיופיע שגיאה שתפס, ישלח גם את אותה שגיאה
    while True:
        try:
            text = input("Enter an expression: ") #מקבל את התרגיל
            tokens = Tokenizer(text).tokenize() #ממיר אותו לרשימת טוקנים
            validates = Validator(tokens).validate() #מוודא שהקלט תקין
            text2 = Parser(validates).parse() #ממיר אותו לpostfix
            calculate = Calculate(text2).calculate() #מחשב ומחזיר את החישוב הסופי
            print(calculate) #מדפיס את האיבר הסופי
        except SyntaxError as e:
            print(f"Syntax Error: {e}")
        except (ValueError, ZeroDivisionError, OverflowError) as e: #אם יש שגיאה מסויימת מאוסף השגיאות הבאות הוא לא יקריס את התוכנית, וישלח הודעת שגיאה
            print(f"Calculation error: {e}")


if __name__ == "__main__":
    main()