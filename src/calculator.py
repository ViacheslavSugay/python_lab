import re

TOKEN_RE = re.compile(r"\s*(\d+(?:\.\d+)?|\*\*|//|[+\-*/%()])")
Token = tuple[str, float | None]


def tokenize(expression: str) -> list[Token]:
    """
    Токенизирует математическое выражение.

    Разбивает входную строку на токены (числа и операторы) с проверкой
    корректности выражения. Удаляет все пробелы перед обработкой.

    Returns: list[Token]: Список токенов, где каждый токен - кортеж (тип, значение)
    """
    expression = expression.replace(" ", "")
    if not expression.strip():
        raise ValueError("Пустое выражение")

    i = 0
    # если нашли точку - начинаем анализ
    while i < len(expression):
        if expression[i] == '.':
            # находим границы числа
            start = i
            while start > 0 and (expression[start - 1].isdigit() or expression[start - 1] == '.'):
                start -= 1
            end = i
            while end < len(expression) - 1 and (expression[end + 1].isdigit() or expression[end + 1] == '.'):
                end += 1

            number_part = expression[start:end + 1]
            # проверка количества точек
            dot_count = number_part.count('.')
            if dot_count > 1:
                raise ValueError(f"В числе несколько точек: '{number_part}'")
            # проверка корректности дробных чисел
            if number_part.startswith('.') and (start == 0 or not expression[start - 1].isdigit()):
                if end == len(expression) - 1 or not expression[end + 1].isdigit():
                    raise ValueError(f"Некорректное дробное число: '{number_part}'")
            if number_part.endswith('.') and (end == len(expression) - 1 or not expression[end + 1].isdigit()):
                if start == 0 or not expression[start - 1].isdigit():
                    raise ValueError(f"Некорректное дробное число: '{number_part}'")
        i += 1

    # проверка наличия операторов
    if not any(op in expression for op in ['+', '-', '*', '/', '%', '(', ')', '**', '//']):
        raise ValueError("В выражении отсутствуют операторы")
    # проверка наличия операндов
    if not any(char.isdigit() for char in expression):
        raise ValueError("В выражении отсутствуют операнды")

    pos = 0
    out: list[Token] = []

    while pos < len(expression):
        m = TOKEN_RE.match(expression, pos)
        if not m:
            raise ValueError(f"Неизвестный символ '{expression[pos]}'")
        t = m.group(1)
        pos = m.end()

        if t[0].isdigit():
            out.append(("NUM", float(t)))
        else:
            out.append((t, None))
    return out


def infix_to_rpn(tokenize_list: str) -> list[float | str]:
    """
    Преобразует инфиксное выражение в обратную польскую запись (RPN).

    Использует алгоритм shunting yard для преобразования выражения
    из инфиксной нотации в обратную польскую запись. Обрабатывает
    унарные и бинарные операторы, скобки и приоритеты операций.

    Returns: list[float | str]: Список токенов в RPN формате
    """
    tokenize_list = tokenize(tokenize_list)
    output, stack = [], []
    prev_token = None
    i = 0

    while i < len(tokenize_list):
        el = tokenize_list[i]

        if el[0] == "NUM":
            output.append(el[1])
        elif el[0] in ['+', '-', '*', '/', '//', '**', '%', '(', ')']:
            is_unary = False
            if el[0] in ['+', '-']:
                if prev_token is None:
                    is_unary = True
                elif prev_token[0] in ['+', '-', '*', '/', '//', '**', '%', '(']:
                    is_unary = True

            if not is_unary and prev_token is not None:
                if prev_token[0] in ['+', '-', '*', '/', '//', '**', '%'] and el[0] not in ['(', ')']:
                    raise ValueError(f"Два бинарных оператора подряд: '{prev_token[0]}' и '{el[0]}'")

            if is_unary:
                if el[0] == '-':
                    output.append(0.0)
                    stack.append('-')
            else:
                if el[0] in ['+', '-']:
                    if len(stack) == 0 or stack[-1] == '(':
                        stack.append(el[0])
                    elif el[0] in ['+', '-', '*', '/', '//', '**', '%']:
                        output.append(stack.pop())
                        stack.append(el[0])
                elif el[0] in ['*', '/', '//', '%']:
                    if len(stack) == 0 or stack[-1] == '(' or stack[-1] in ['-', '+']:
                        stack.append(el[0])
                    elif el[0] in ['*', '/', '//', '**', '%']:
                        output.append(stack.pop())
                        stack.append(el[0])
                elif el[0] == '**':
                    if len(stack) == 0 or stack[-1] == '(' or stack[-1] in ['*', '/', '//', '%']:
                        stack.append(el[0])
                    elif el[0] == '**':
                        output.append(stack.pop())
                        stack.append(el[0])
                elif el[0] == '(':
                    stack.append(el[0])
                elif el[0] == ')':
                    found = False
                    temp_stack = []
                    while stack:
                        top = stack.pop()
                        if top == '(':
                            found = True
                            break
                        temp_stack.append(top)
                    if not found:
                        raise ValueError("Непарная закрывающая скобка")
                    while temp_stack:
                        output.append(temp_stack.pop())
        elif el[0] == 'EOF':
            break

        prev_token = el
        i = i + 1

    if '(' in stack:
        raise ValueError("Непарная открывающая скобка")

    while stack:
        output.append(stack.pop())
    return output


def calculate_rpn(expression: str) -> float:
    """
    Вычисляет значение математического выражения.

    Принимает математическое выражение в виде строки, преобразует его
    в RPN и вычисляет результат. Обрабатывает все основные арифметические
    операции с проверкой ошибок.

    Returns: float - Результат вычисления выражения
    """
    expression = infix_to_rpn(expression)
    stack = []
    for el in range(len(expression)):
        if isinstance(expression[el], (int, float)):
            stack.append(expression[el])
        elif expression[el] in ['+', '-', '*', '/', '//', '%', '**']:
            if len(stack) < 2:
                raise ValueError("Недостаточно операндов для операции")
            operand2 = stack.pop()
            operand1 = stack.pop()
            if expression[el] == '+':
                value = operand1 + operand2
            elif expression[el] == '-':
                value = operand1 - operand2
            elif expression[el] == '*':
                value = operand1 * operand2
            elif expression[el] == '/':
                if operand2 == 0:
                    raise ValueError("Деление на ноль")
                value = operand1 / operand2
            elif expression[el] == '//':
                if not (int(operand1) == float(operand1) and int(operand2) == float(operand2)):
                    raise ValueError("Операция // допустима только для целых чисел")
                if operand2 == 0:
                    raise ValueError("Целочисленное деление на ноль")
                value = operand1 // operand2
            elif expression[el] == '%':
                if not (int(operand1) == float(operand1) and int(operand2) == float(operand2)):
                    raise ValueError("Операция % допустима только для целых чисел")
                if operand2 == 0:
                    raise ValueError("Остаток от деления на ноль")
                value = operand1 % operand2
            elif expression[el] == '**':
                try:
                    value = operand1 ** operand2
                except OverflowError:
                    raise OverflowError("Результат вычисления слишком большой")
            stack.append(value)
    return round(stack[0], 2)