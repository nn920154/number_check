
import math

class NumberAnalyzer:
    def __init__(self, number: int):
        # Инициализируем объект и сохраняем число внутри него
        self.number = number

    def check_sign(self):
        if self.number > 0:
            print("Положительное: да")
        elif self.number < 0:
            print("Положительное: нет")
        else:
            print("0 является ни положительным, ни отрицательным числом!")

    def check_even_odd(self):
        if self.number % 2 == 0:
            print("Чётное: да")
        else:
            print("Чётное: нет")

    def check_division(self, divider: int):
        if self.number % divider == 0:
            print(f"Делится на {divider}: да")
        else:
            print(f"Делится на {divider}: нет")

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
            print("Простое число: да")
        else:
            print("Простое число: нет")

    # Проверяем, является ли число полным квадратом
    def _is_perfect_square(self) -> bool:
        if self.number < 0:
            return False
        root = math.isqrt(self.number)
        return root * root == self.number

    def check_perfect_square(self):
        if self._is_perfect_square():
            print("Полный квадрат: да")
        else:
            print("Полный квадрат: нет")

    def count_digits(self):
        count = len(str(abs(self.number)))
        print(f"Количество цифр: {count}")

    def run_all_checks(self):
        print(f"\nВаше число: {self.number}")
        self.check_sign()
        self.check_even_odd()
        self.check_division(3)
        self.check_division(5)
        self.check_prime()
        self.check_perfect_square()
        self.count_digits()


# --- Основная часть программы ---

while True:
    while True:
        user_input = input("Введи свое число для проверки: ").strip()
        try:
            num = int(user_input)
            break
        except ValueError:
            print("Введи целое число для проверки!")

    # Создаем объект и запускаем анализ
    analyzer = NumberAnalyzer(num)
    analyzer.run_all_checks()

    # Спрашиваем, нужно ли проверить еще одно число
    while True:
        answer = input("\nПроверить ещё одно число? (да/нет): ").strip().lower()

        if answer == "да":
            break
        elif answer == "нет":
            print("Работа программы завершена.")
            exit()
        else:
            print("Введите 'да' или 'нет'.")
