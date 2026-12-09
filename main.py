"""
Практическая работа №3 (Вариант 4).
Расчёт стоимости покупки с учётом скидки через аргументы командной строки.
"""

import argparse
import sys
from datetime import datetime


def log_error(exc, message):
    """Записывает ошибку в файл errors.log в режиме добавления."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"[{timestamp}] {type(exc).__name__}:\n"
        f"{exc}\n"
        f"Message: {message}\n\n"
    )
    with open("errors.log", "a", encoding="utf-8") as f:
        f.write(entry)


def main():
    # Настройка аргументов командной строки
    parser = argparse.ArgumentParser(description="Расчёт стоимости покупки")
    parser.add_argument("product", help="Название товара")
    parser.add_argument("price", type=float, help="Цена товара")
    parser.add_argument("--quantity", type=int, default=1, help="Количество товара")
    parser.add_argument("--discount", type=float, default=None, help="Размер скидки в процентах")
    parser.add_argument("--currency", default="RUB", help="Валюта")
    parser.add_argument("--verbose", action="store_true", help="Подробный вывод")

    # Перехватываем ошибки argparse (например, если price ввели буквами)
    try:
        args = parser.parse_args()
    except SystemExit as e:
        if e.code != 0: # Если это не вызов --help
            log_error(ValueError("Ошибка парсинга аргументов"), "Ошибка при вводе аргументов командной строки")
        sys.exit(e.code)

    # Основная логика с обработкой исключений
    try:
        # Проверки на корректность ввода
        if not args.product.strip():
            raise ValueError("Название товара не должно быть пустым.")
        if args.price <= 0:
            raise ValueError("Цена должна быть больше нуля.")
        if args.quantity <= 0:
            raise ValueError("Количество должно быть больше нуля.")
        
        # Вычисление суммы
        total = args.price * args.quantity
        
        # Определение скидки
        if args.discount is not None:
            if not (0 <= args.discount <= 100):
                raise ValueError("Скидка должна быть от 0 до 100%.")
            discount_percent = args.discount
        else:
            if total >= 15000:
                discount_percent = 15
            elif total >= 10000:
                discount_percent = 10
            elif total >= 5000:
                discount_percent = 5
            else:
                discount_percent = 0

        discount_amount = total * discount_percent / 100
        final_price = total - discount_amount

        # Вывод результатов
        if args.verbose:
            print(f"Product: {args.product}")
            print(f"Price: {args.price:g}")
            print(f"Quantity: {args.quantity}")
            print(f"Total price: {total:g}")
        
        print(f"Discount: {discount_percent:g}%")
        print(f"Discount amount: {discount_amount:g}")
        print(f"Final price: {final_price:g} {args.currency}")

    except ValueError as e:
        # Логирование и вывод ошибки для пользователя
        log_error(e, "Ошибка при проверке аргументов или выполнении расчёта")
        print(f"Ошибка: {e}")
        sys.exit(1)
    except Exception as e:
        log_error(e, "Непредвиденная ошибка при выполнении программы")
        print("Произошла непредвиденная ошибка. Подробности в errors.log")
        sys.exit(1)


if __name__ == "__main__":
    main()