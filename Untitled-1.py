"""
Главный модуль приложения "Командный калькулятор".
Предоставляет интерактивный интерфейс командной строки.
"""

import sys
from calculator import add, subtract, multiply, divide, power


def display_menu():
    """Отображение меню калькулятора."""
    print("\n" + "=" * 40)
    print("      КОМАНДНЫЙ КАЛЬКУЛЯТОР v1.0")
    print("=" * 40)
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    print("4. Деление")
    print("5. Возведение в степень")
    print("6. Выход")
    print("=" * 40)


def get_number(prompt: str) -> float:
    """
    Безопасный ввод числа от пользователя.

    Args:
        prompt: Сообщение для пользователя

    Returns:
        Введённое число
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка: Пожалуйста, введите корректное число.")


def perform_calculation(choice: str):
    """
    Выполнение выбранной операции.

    Args:
        choice: Выбор пользователя (номер операции)
    """
    operations = {
        "1": ("Сложение", "+", add),
        "2": ("Вычитание", "-", subtract),
        "3": ("Умножение", "*", multiply),
        "4": ("Деление", "/", divide),
        "5": ("Возведение в степень", "^", power),
    }

    if choice not in operations:
        print("Неверный выбор. Пожалуйста, выберите от 1 до 6.")
        return

    name, symbol, func = operations[choice]

    print(f"\n--- {name} ---")
    a = get_number("Введите первое число: ")
    b = get_number("Введите второе число: ")

    try:
        result = func(a, b)
        print(f"\n{a} {symbol} {b} = {result}")

        # Дополнительная информация для некоторых операций
        if isinstance(result, float) and result == int(result):
            print(f"  (или {int(result)} как целое число)")

    except ZeroDivisionError as e:
        print(f"Ошибка: {e}")
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")


def main():
    """Главная функция приложения."""
    print("Добро пожаловать в командный калькулятор!")
    print("Этот проект создан для обучения работе с Git и GitHub.")

    while True:
        display_menu()
        choice = input("\nВыберите операцию (1-6): ").strip()

        if choice == "6":
            print("\nСпасибо за использование калькулятора! До свидания.")
            sys.exit(0)

        perform_calculation(choice)

        # Пауза перед следующим действием
        input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    main()
