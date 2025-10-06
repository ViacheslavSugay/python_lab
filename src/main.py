from calculator import calculate_rpn


def main() -> None:
    """
    Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """


    s = input()
    print(calculate_rpn(s), "Молодец!")

if __name__ == "__main__":
    main()
