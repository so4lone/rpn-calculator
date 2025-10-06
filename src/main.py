import re
from typing import List


def tokenize(expression: str) -> List[str]:
    expression = re.sub(r'\s+', '', expression)
    tokens = re.findall(r'\d+\.?\d*|[+\-*/()]', expression)
    if not tokens:
        raise ValueError("Empty expression")

    processed = []
    for i, token in enumerate(tokens):
        if token == '-' and (i == 0 or tokens[i - 1] in '(+-*/'):
            processed.append('~')  # унарный минус
        else:
            processed.append(token)
    return processed


def precedence(op: str) -> int:
    if op == '~':
        return 3
    if op in ('+', '-'):
        return 1
    if op in ('*', '/'):
        return 2
    return 0


def is_operator(token: str) -> bool:
    return token in '+-*/~'


def infix_to_rpn(tokens: List[str]) -> List[str]:
    output = []
    operators = []

    for token in tokens:
        if re.match(r'^\d+\.?\d*$', token):  # только положительные числа!
            output.append(token)
        elif token == '(':
            operators.append(token)
        elif token == ')':
            while operators and operators[-1] != '(':
                output.append(operators.pop())
            if not operators:
                raise ValueError("Mismatched parentheses")
            operators.pop()  # remove '('
        elif is_operator(token):
            while (operators and
                   operators[-1] != '(' and
                   precedence(operators[-1]) >= precedence(token)):
                output.append(operators.pop())
            operators.append(token)
        else:
            raise ValueError(f"Unknown token: {token}")

    while operators:
        if operators[-1] in '()':
            raise ValueError("Mismatched parentheses")
        output.append(operators.pop())

    return output


def evaluate_rpn(rpn: List[str]) -> float:
    stack = []
    for token in rpn:
        if re.match(r'^\d+\.?\d*$', token):
            stack.append(float(token))
        elif token == '~':
            if len(stack) < 1:
                raise ValueError("Invalid RPN: unary minus without operand")
            a = stack.pop()
            stack.append(-a)
        elif token in '+-*/':
            if len(stack) < 2:
                raise ValueError("Invalid RPN expression")
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                if b == 0:
                    raise ZeroDivisionError("Division by zero")
                stack.append(a / b)
        else:
            raise ValueError(f"Unknown token in RPN: {token}")
    if len(stack) != 1:
        raise ValueError("Invalid RPN expression")
    return stack[0]


def calculate(expression: str) -> float:
    tokens = tokenize(expression)
    rpn = infix_to_rpn(tokens)
    result = evaluate_rpn(rpn)
    return result


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        expr = " ".join(sys.argv[1:])
    else:
        expr = input("Введите арифметическое выражение: ")

    try:
        result = calculate(expr)
        print(f"Результат: {result}")
    except Exception as e:
        print(f"Ошибка: {e}")
