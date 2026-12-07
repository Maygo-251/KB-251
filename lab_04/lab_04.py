import re

PRECEDENCE = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "^": 3,
}

RIGHT_ASSOCIATIVE = {"^"}


def tokenize(expression: str) -> list[str]:
    """Розбиває математичний вираз на токени: числа, оператори та дужки."""
    tokens = re.findall(r"\d+(?:\.\d+)?|[+\-*/^()]", expression.replace(" ", ""))
    if not tokens:
        raise ValueError("Порожній або некоректний математичний вираз.")
    return tokens


def infix_to_rpn(expression: str) -> list[str]:
    """Етап 1: перетворює інфіксний вираз у зворотний польський запис (ЗПН)."""
    tokens = tokenize(expression)
    output: list[str] = []
    stack: list[str] = []

    for token in tokens:
        if re.fullmatch(r"\d+(?:\.\d+)?", token):
            output.append(token)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack or stack[-1] != "(":
                raise ValueError("Неузгоджені дужки у виразі.")
            stack.pop()  # Видаляємо відкриваючу дужку '('
        elif token in PRECEDENCE:
            while stack and stack[-1] in PRECEDENCE:
                top = stack[-1]
                should_pop = (
                    token not in RIGHT_ASSOCIATIVE and PRECEDENCE[top] >= PRECEDENCE[token]
                ) or (
                    token in RIGHT_ASSOCIATIVE and PRECEDENCE[top] > PRECEDENCE[token]
                )
                if should_pop:
                    output.append(stack.pop())
                else:
                    break
            stack.append(token)
        else:
            raise ValueError(f"Невідомий символ: {token}")

    while stack:
        top = stack.pop()
        if top == "(":
            raise ValueError("Неузгоджені дужки у виразі.")
        output.append(top)

    return output


def evaluate_rpn(rpn_tokens: list[str]) -> float:
    """Етап 2: обчислює значення виразу у зворотному польському записі."""
    stack: list[float] = []

    for token in rpn_tokens:
        if re.fullmatch(r"\d+(?:\.\d+)?", token):
            stack.append(float(token))
        elif token in PRECEDENCE:
            if len(stack) < 2:
                raise ValueError("Некоректний ЗПН-вираз: недостатньо операндів.")
            b = stack.pop()
            a = stack.pop()

            if token == "+":
                res = a + b
            elif token == "-":
                res = a - b
            elif token == "*":
                res = a * b
            elif token == "/":
                if b == 0:
                    raise ZeroDivisionError("Ділення на нуль.")
                res = a / b
            elif token == "^":
                res = a ** b

            stack.append(res)
        else:
            raise ValueError(f"Невідомий токен у ЗПН: {token}")

    if len(stack) != 1:
        raise ValueError("Некоректний ЗПН-вираз: зайві елементи у стеку.")

    return stack[0]


def main() -> None:
    expr = input("Введіть математичний вираз: ").strip()
    if not expr:
        expr = "3 + 4 * 2 / (1 - 5) ^ 2"
        print(f"Використано приклад: {expr}")

    rpn = infix_to_rpn(expr)
    result = evaluate_rpn(rpn)

    formatted_result = int(result) if result.is_integer() else result
    print("ЗПН:", " ".join(rpn))
    print("Результат:", formatted_result)


if __name__ == "__main__":
    main()