import pytest

from Calculate import Calculate
from Parser import Parser
from Tokenizer import Tokenizer
from Validator import Validator

HANDLED_ERRORS = (SyntaxError, ValueError, ZeroDivisionError, OverflowError)


def evaluate(expression):
    tokens = Tokenizer(expression).tokenize()
    validated_tokens = Validator(tokens).validate()
    postfix = Parser(validated_tokens).parse()
    return Calculate(postfix).calculate()


@pytest.mark.parametrize("expression", [
    "2*^3",
    "hello",
    "",
    "   ",
    "\t \t",
    "4?2",
    "5 5",
    "3..5",
    "()",
    "(5",
    "5)",
    "5(3)",
    "5+",
    "*5",
    "!3",
])
def test_invalid_input(expression):
    with pytest.raises(HANDLED_ERRORS):
        evaluate(expression)


@pytest.mark.parametrize("expression, expected", [
    ("1+2", 3),
    ("5-3", 2),
    ("4*2.5", 10),
    ("9/2", 4.5),
    ("2^3", 8),
    ("7%3", 1),
    ("5$3", 5),
    ("3$5", 5),
    ("3@5", 4),
    ("~3", -3),
    ("3!", 6),
    ("0!", 1),
    ("123#", 6),
    ("-5", -5),
    ("(-3)", -3),
    ("4*-2", -8),
    ("2^-1", 0.5),
])
def test_simple_expressions(expression, expected):
    assert evaluate(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression, expected", [
    ("2+--(3+4)*2^2-6/3", 28),
    ("((2+3)*4)-(6/2)+5^2", 42),
    ("10+2*(3+4)-(8%3)^2", 20),
    ("2+(-2)^2*(3+1)", 18),
    ("(1 + 2) * (3 + 4) - 5 ^ 2", -4),
    ("\t100 / (2 + 3) / 4 - 1 ", 4),
    ("2 ^ 3 ^ 2 - (10 - 4 - 3)", 61),
    ("~2 ^ 2 + 3 * -(4 - 6)", 10),
    ("((((1 + 2)))) * (5$3) - (4@8)", 9),
    ("(3!) + (4!) / (2 ^ 3) - 1", 8),
    ("(123#) * 2 + (99#) - (7 % 4)", 27),
    ("(-(5 + 5)) * 2 + 30 / -3 + 50", 20),
    ("1.5 * 4 - 0.5 * (10 - 2 * 3)", 4),
    ("  7 - 3 - 2 - 1 + 8 / 4 / 2  ", 2),
    ("~(2 + 3) * 2 ^ 2 + (6@2)", -16),
    ("2 * (3 + (4 - (5 - (6 + 1))))", 18),
    ("(10 % 4) ^ 2 + (2 $ 9) * (3!)", 58),
    ("4 ^ -1 * 8 + --2 - - -2", 2),
    ("(-2) ^ 3 + (-2) ^ 2 - (1 - 3)", -2),
    ("100 - ~(3 * 3) - (12 / 4 * 3)", 100),
    ("3 * (2 + ~4) ^ 2 / (6 - 3)", 4),
    ("0.1 + 0.2 + (5 $ 2.5) * 0.5", 2.8),
    ("((1 + 1) * (2 + 2)) ^ 2 / 16", 4),
    ("(5!) / (4!) + (12#) * (3 @ 5)", 17),
])
def test_complex_expressions(expression, expected):
    assert evaluate(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression, expected", [
    ("10-4-3", 3),
    ("8/4/2", 1),
    ("2^3^2", 64),
    ("--5", 5),
    ("5--5", 10),
    ("5---5", 0),
    ("~-3", 3),
    ("5+~3", 2),
    ("~5+10+~1", 4),
    ("3!!", 720),
    ("((((((7))))))", 7),
    ("2*-3^2", 18),
    ("~2^2", 4),
])
def test_edge_cases(expression, expected):
    assert evaluate(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression", [
    "~~3",
    "~-~1",
    "3~",
    "6~~5",
    "5**5",
    "5+*5",
    "(5)(3)",
    "((5)",
])
def test_edge_invalid(expression):
    with pytest.raises(HANDLED_ERRORS):
        evaluate(expression)


@pytest.mark.parametrize("expression", [
    "5/0",
    "1/(3-3)",
    "7%0",
    "0^-1",
])
def test_division_by_zero(expression):
    with pytest.raises(ZeroDivisionError):
        evaluate(expression)


@pytest.mark.parametrize("expression", [
    "3.5!",
    "(-3)!",
    "(-8)^(1/3)",
])
def test_undefined_expressions(expression):
    with pytest.raises(ValueError):
        evaluate(expression)


@pytest.mark.parametrize("expression", [
    "171!",
    "10^400",
    "1000000^1000000",
    "10^308*10",
])
def test_result_too_large(expression):
    with pytest.raises(OverflowError):
        evaluate(expression)
