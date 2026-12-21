from abc import ABC, abstractmethod


class Operator(ABC):
    def __init__(self, symbol, precedence):
        self.symbol = symbol
        self.precedence = precedence
    def __repr__(self):
        return f"Operator({self.symbol}, {self.precedence})"


class BinaryOperator(Operator):
    @abstractmethod
    def calculate(self, num1, num2):
        pass


class UnaryOperator(Operator):
    def __init__(self, symbol, precedence, is_left_unary):
        super().__init__(symbol, precedence)
        self.isLeftUnary = is_left_unary

    @abstractmethod
    def calculate(self, num1):
        pass


class Addition(BinaryOperator):
    def __init__(self):
        super().__init__("+", 1)

    def calculate(self, num1, num2):
        return num1 + num2


class Minus(BinaryOperator):
    def __init__(self):
        super().__init__("-", 1)

    def calculate(self, num1, num2):
        return num1 - num2


class Division(BinaryOperator):
    def __init__(self):
        super().__init__("/", 2)

    def calculate(self, num1, num2):
        if num2 == 0:
            raise ZeroDivisionError("Cant divide by zero")
        return num1 / num2


class Multiplication(BinaryOperator):
    def __init__(self):
        super().__init__("*", 2)

    def calculate(self, num1, num2):
        return num1 * num2


class To_The_Powers(BinaryOperator):
    def __init__(self):
        super().__init__("^", 3)

    def calculate(self, num1, num2):
        if num2 < 0 and num1 == 0:
            raise ZeroDivisionError("Cant divide by zero")
        if num1 < 0 and not num2.is_integer():
            raise ValueError("Cant raise negative number to a fractional number")
        try:
            return num1 ** num2
        except OverflowError:
            raise OverflowError("result too big")


class Modelu(BinaryOperator):
    def __init__(self):
        super().__init__("%", 4)

    def calculate(self, num1, num2):
        if num2 == 0:
            raise ZeroDivisionError("Modelu cannot calculate zero")
        return num1 % num2


class Max(BinaryOperator):
    def __init__(self):
        super().__init__("$", 5)

    def calculate(self, num1, num2):
        return num1 if num1 > num2 else num2


class Min(BinaryOperator):
    def __init__(self):
        super().__init__("&", 5)

    def calculate(self, num1, num2):
        return num1 if num1 < num2 else num2


class Avg(BinaryOperator):
    def __init__(self):
        super().__init__("@", 5)

    def calculate(self, num1, num2):
        return (num1 + num2) / 2


class Tilda_Op(UnaryOperator):
    def __init__(self):
        super().__init__("~", 6,True)

    def calculate(self, num1):
        return -1 * num1


class UnaryMinus(UnaryOperator):
    def __init__(self):
        super().__init__("unary_minus", 2.5,True)

    def calculate(self, num1):
        return -1 * num1


class SignMinus(UnaryOperator):
    def __init__(self):
        super().__init__("sign_minus", 7,True)

    def calculate(self, num1):
        return -1 * num1


class Factorial(UnaryOperator):
    def __init__(self):
        super().__init__("!", 6,False)

    def calculate(self, num1):
        if not num1.is_integer():
            raise ValueError("Factorial can only calculate integers")
        if num1 < 0:
            raise ValueError("Factorial of negative number")
        if num1 >= 171:
            raise OverflowError("Factorial of greater than 171 (limit of float in python)")
        num = num1
        sum = 1
        while num > 0:
            sum = sum * num
            num = num - 1
        return sum


class hashtag(UnaryOperator):
    def __init__(self):
        super().__init__("#", 6,False)

    def calculate(self, num1):
        if not num1.is_integer():
            raise ValueError("Hashtag can only calculate integers")
        if num1 < 0:
            raise ValueError("Hashtag of negative number")
        num = num1
        result = 0
        while num:
            result = result + num % 10
            num = num // 10
        return result


OPERATORS = {
    "+": Addition(),
    "-": Minus(),
    "/": Division(),
    "*": Multiplication(),
    "^": To_The_Powers(),
    "%": Modelu(),
    "$": Max(),
    "&": Min(),
    "@": Avg(),
    "~": Tilda_Op(),
    "unary_minus": UnaryMinus(),
    "sign_minus": SignMinus(),
    "!": Factorial(),
    "#": hashtag()
}

