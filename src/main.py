from src.calculator import Calculator


def main() -> None:
    """
    Является точкой входа в приложение.
    Через бесконечный цикл принимает выражение и выводит результат вычислений.
    :return: Данная функция ничего не возвращает
    """

    while True:
        try:
            expression = input('Введите ваше выражение (Для выхода напишите "x" в любом регистре): ')
            if expression.lower() == 'x':
                break
            calculator = Calculator(expression)
            calculator.tokenize()
            calculator.evaluate()
            print(calculator.value)
        except Exception as e:
            print(e)


if __name__ == "__main__":
    main()
