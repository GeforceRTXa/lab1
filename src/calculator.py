from src.constants import NUMS, OPERATORS
from src.custorm_errors import MethodIsNotCalledError


class Calculator:
    """
    Класс, в котором обрабатывается введенное выражение.
    :param expression: Выражение, подающееся на вход
    """
    def __init__(self, expression: str):
        self.expression = expression
        self.tokens = None
        self.value = None

    def tokenize(self):
        """
        Метод для токенизации.
        Берет выражение из self.expression и записывает результат в self.tokens
        """
        token = ''
        self.tokens = []
        is_dot_in_token = False
        for char in self.expression:
            if char == '.':
                if is_dot_in_token:
                    raise SyntaxError('Invalid expression')
                is_dot_in_token = True
                token += char
            elif char == ' ' or char in OPERATORS:
                if token:
                    if token[-1] == '.':
                        raise SyntaxError('Invalid expression')
                    self.tokens.append(token)
                    token = ''
                    is_dot_in_token = False
                if char in OPERATORS:
                    self.tokens.append(char)
            elif char in NUMS:
                token += char
            else:
                raise SyntaxError('Invalid character in expression')
        if token:
            if token[-1] == '.':
                raise SyntaxError('Invalid expression')
            self.tokens.append(token)

    def evaluate(self):
        """
        Метод, считающий результат выражения из токенов в rpn.
        Берет токены из self.tokens и записывает результат в self.value
        Для работы обязательно сначала вызвать метод .tokenize()
        """
        if self.tokens is None:
            raise MethodIsNotCalledError('You must call tokenize() first')
        stack = []
        stack_lengths = []
        for token in self.tokens:
            if token in OPERATORS:
                if token == '(':
                    stack_lengths.append(len(stack))
                elif token == ')':
                    if len(stack_lengths) == 0:
                        raise SyntaxError('Invalid expression')
                    end_stack_length = len(stack)
                    start_stack_length = stack_lengths.pop()
                    if start_stack_length + 1 != end_stack_length:
                        raise SyntaxError('Invalid expression')
                else:
                    if token == '~':
                        if len(stack) < 1:
                            raise SyntaxError('Invalid expression')
                        number = stack.pop()
                        stack.append(-number)
                    else:
                        if len(stack) < 2:
                            raise SyntaxError('Invalid expression')
                        number_1 = stack.pop()
                        number_2 = stack.pop()
                        if token == '+':
                            stack.append(number_2 + number_1)
                        elif token == '-':
                            stack.append(number_2 - number_1)
                        elif token == '*':
                            stack.append(number_2 * number_1)
                        elif token == '/':
                            if number_1 == 0:
                                raise ZeroDivisionError('Division by zero')
                            stack.append(number_2 / number_1)
                        elif token == '$':
                            if number_1 == 0:
                                raise ZeroDivisionError('Division by zero')
                            stack.append(number_2 // number_1)
                        elif token == '%':
                            if number_1 == 0:
                                raise ZeroDivisionError('Division by zero')
                            stack.append(number_2 % number_1)
                        elif token == '^':
                            if number_1 * len(str(number_2)) >= 4000:
                                raise OverflowError('too big number in power')
                            if number_2 == 0 and number_1 <= 0:
                                raise ValueError('Invalid power')
                            result = number_2 ** number_1
                            if isinstance(result, complex):
                                raise ValueError('Invalid power')
                            stack.append(number_2 ** number_1)
            else:
                if len(token) >= 2000:
                    raise OverflowError('Too big number')
                if '.' in token:
                    stack.append(float(token))
                else:
                    stack.append(int(token))
        if len(stack) == 1 and len(stack_lengths) == 0:
            self.value = round(stack[0], 2)
        else:
            raise SyntaxError('Invalid expression')
