import signal
import sys

from calculator import calculate_rpn

def signal_handler(sig: int, frame) -> None:
    """Обработчик сигналов для Ctrl+C и Ctrl+f2"""
    if sig == signal.SIGINT:
        print("\nПользователь завершил программу")
        sys.exit(0)


def main() -> None:
    """
    Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """
    signal.signal(signal.SIGINT, signal_handler)

    while True:
        try:
            s = input()
            print(calculate_rpn(s))
        except KeyboardInterrupt:
            break
        except EOFError:
            print("\nКонец файла")
            break
        except Exception as e:
            print(f"Ошибка: {e}")
            continue

if __name__ == "__main__":
    main()