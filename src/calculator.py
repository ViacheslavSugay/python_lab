
def infix_to_rpn(expression):
    if not expression or expression.isspace():
        raise ValueError("Пустое выражение")
    if ('-' not in expression) and ('+' not in expression) and ('*' not in expression) and ('/' not in expression):
        raise ValueError("В выражении нет числа")
    output, stack = [], []
    expression = expression.replace(' ', '')
    ln = len(expression)
    i = 0
    while i < ln:
        char = expression[i]
        if not char.isdigit() and char not in '-+/*':
            raise ValueError("Недопустимый символ")

        if char.isdigit() or char == '.':
            auxiliary = ''
            have_dot = False
            while i < ln and (expression[i].isdigit() or expression[i] == '.'):
                if expression[i] == '.':
                    if have_dot:
                        raise ValueError(f"Несколько точек в числе")
                    have_dot = True
                auxiliary += expression[i]
                i += 1

            if auxiliary == '.':
                raise ValueError(f"Некорректное число: '{auxiliary}'")
            if auxiliary.endswith('.'):
                raise ValueError(f"Число не может заканчиваться точкой: '{auxiliary}'")

            output.append(auxiliary)
            last_was_operator = False
            last_was_digit = True

        elif char in ['+', '-', '*', '/']:
            is_unary = False
            if char in ['-', '+']:
                if i == 0 or expression[i-1] in ['+', '*', '-', '/']:
                    is_unary = True
            if is_unary:
                if char == '-':
                    output.append('0')
                    stack.append('-')
                i += 1
            else:

                while stack:
                    last = stack[-1]
                    if ((char in ['+', '-'] and last in ['*', '/']) or
                            (char in ['+', '-'] and last in ['+', '-']) or
                            (char in ['*', '/'] and last in ['*', '/'])):
                        output.append(stack[-1])
                        stack.pop()
                    else:
                        break
                stack.append(char)
                i += 1
        else:
            i += 1

    while stack:
        output.append(stack[-1])
        stack.pop()

    return output


def calculate_rpn(expression):
    expression = infix_to_rpn(expression)
    stack = []
    for i in range(len(expression)):
        if expression[i].isdigit() or '.' in expression[i]:
            stack.append(expression[i])
        elif expression[i] in ['+', '-', '*', '/']:
            if len(stack) < 2:
                raise ValueError("Два бинарных оператора подряд")
            if expression[i] == '+':
                stack.append(float(stack[-2]) + float(stack[-1]))
            elif expression[i] == '-':
                stack.append(float(stack[-2]) - float(stack[-1]))
            elif expression[i] == '*':
                stack.append(float(stack[-2]) * float(stack[-1]))
            elif expression[i] == '/':
                stack.append(float(stack[-2]) / float(stack[-1]))
            stack.pop(-2)
            stack.pop(-2)
    if int(stack[0]) == float(stack[0]):
        stack[0] = int(stack[0])
    return stack[0]


