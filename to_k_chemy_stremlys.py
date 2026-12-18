
import argparse
from datetime import datetime
import math


# Записываем информацию об ошибках в файл
def log_error(error, message):
    with open("errors.log", "a", encoding="utf-8") as file:
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{date}] {type(error).__name__}:\n")
        file.write(f"{error}\n")
        file.write(f"Message: {message}\n\n")


class NumberAnalyzer:
    def __init__(self, number: int):
        self.number = number

    def check_sign(self):
        if self.number > 0:
            print("Positive: Yes")
        elif self.number < 0:
            print("Positive: No")
        else:
            print("Positive: No")

    def check_even_odd(self):
        if self.number % 2 == 0:
            print("Even: Yes")
        else:
            print("Even: No")

    def check_division(self, divider: int):
        if self.number % divider == 0:
            print(f"Divisible by {divider}: Yes")
        else:
            print(f"Divisible by {divider}: No")

    def _is_prime(self) -> bool:
        if self.number <= 1:
            return False
        if self.number == 2:
            return True
        if self.number % 2 == 0:
            return False

        for i in range(3, int(self.number**0.5) + 1, 2):
            if self.number % i == 0:
                return False
        return True

    def check_prime(self):
        if self._is_prime():
            print("Prime: Yes")
        else:
            print("Prime: No")

    # Проверяем, является ли число полным квадратом
    def _is_perfect_square(self) -> bool:
        if self.number < 0:
            return False
        root = math.isqrt(self.number)
        return root * root == self.number

    def check_perfect_square(self):
        if self._is_perfect_square():
            print("Perfect square: Yes")
        else:
            print("Perfect square: No")

    def count_digits(self):
        count = len(str(abs(self.number)))
        print(f"Number of digits: {count}")

    # Запускаем все проверки сразу
    def run_all_checks(self):
        self.check_sign()
        self.check_even_odd()
        self.check_division(3)
        self.check_division(5)
        self.check_prime()
        self.check_perfect_square()
        self.count_digits()


# Настраиваем аргументы командной строки
def main():
    parser = argparse.ArgumentParser(
        description="Number Analyzer - программа для проверки характеристик числа"
    )

    parser.add_argument("number", nargs="?", help="Число для анализа")
    parser.add_argument("--prime", action="store_true",
                        help="Проверить простоту числа")
    parser.add_argument("--even", action="store_true",
                        help="Проверить четность числа")
    parser.add_argument("--square", action="store_true",
                        help="Проверить полный квадрат")
    parser.add_argument("--all", action="store_true",
                        help="Выполнить все проверки")

    # Получаем переданные аргументы
    args, unknown = parser.parse_known_args()

    try:
        # Проверяем неизвестные аргументы
        if unknown:
            raise ValueError(f"Неизвестные аргументы: {' '.join(unknown)}")

        # Проверяем наличие числа
        if args.number is None:
            raise ValueError("Необходимо указать число для анализа")

        number = int(args.number)

        # Проверяем, выбрал ли пользователь хотя бы одну проверку
        if not (args.prime or args.even or args.square or args.all):
            raise ValueError("Необходимо выбрать параметр анализа")

        analyzer = NumberAnalyzer(number)

        print(f"\nNumber: {number}")

        # Выполняем выбранные проверки
        if args.all:
            analyzer.run_all_checks()
        else:
            if args.prime:
                analyzer.check_prime()
            if args.even:
                analyzer.check_even_odd()
            if args.square:
                analyzer.check_perfect_square()

    except (ValueError, TypeError) as error:
        log_error(error, "Error while analyzing the number")
        print(f"Ошибка: {error}")
        print("Подробности записаны в errors.log")


if __name__ == "__main__":
    main()
