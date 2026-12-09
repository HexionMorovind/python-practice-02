
"""
Практическая работа №2 (Вариант 4).
Расчёт стоимости покупки: несколько товаров подряд.
Скидка: >= 15000 -> 15%, >= 10000 -> 10%, >= 5000 -> 5%.
"""

items = []

"""
Практическая работа №3 (Вариант 4).
Расчёт стоимости покупки через аргументы командной строки.

Примеры:
    python main.py "Wireless Mouse" 2000 --quantity 2
    python main.py "Keyboard" 4500 --quantity 2 --discount 10 --currency USD --verbose
    python main.py --help
"""

import argparse
import sys

from logger import log_error
from purchase import calculate_purchase


class LoggingArgumentParser(argparse.ArgumentParser):
    """argparse, который логирует ошибки разбора в errors.log."""

    def error(self, message):
        exc = ValueError(message)
        log_error(exc, "Error while parsing command-line arguments.")
        self.print_usage(sys.stderr)
        self.exit(2, f"{self.prog}: error: {message}\n")


def build_parser() -> argparse.ArgumentParser:
    parser = LoggingArgumentParser(
        description="Расчёт стоимости покупки с учётом скидки.",
    )
    parser.add_argument("product", help="Название товара")
    parser.add_argument("price", type=float, help="Цена за единицу")
    parser.add_argument(
        "--quantity", "-q", type=int, default=1,
        help="Количество товара (по умолчанию 1)",
    )
    parser.add_argument(
        "--discount", "-d", type=float, default=None,
        help="Скидка в процентах (0–100). Если не задана — "
             "применяются правила: >=15000:15%%, >=10000:10%%, >=5000:5%%",
    )
    parser.add_argument(
        "--currency", "-c", default="RUB",
        help="Валюта (RUB, USD, EUR, ...). По умолчанию RUB",
    )
    parser.add_argument(
        "--verbose", "-v", action="store_true",
        help="Подробный вывод расчёта",
    )
    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if not args.product.strip():
            raise ValueError("Product name must not be empty.")

        result = calculate_purchase(
            price=args.price,
            quantity=args.quantity,
            discount=args.discount,
            currency=args.currency,
        )

        cur = result["currency"]
        if args.verbose:
            print(f"Product: {args.product}")
            print(f"Price: {result['price']:g} {cur}")
            print(f"Quantity: {result['quantity']}")
            print(f"Total price: {result['total']:g} {cur}")
            print(f"Discount: {result['discount']:g}%")
            print(f"Discount amount: {result['discount_amount']:g} {cur}")
        print(f"Final price: {result['final_price']:g} {cur}")
        return 0

    except ValueError as e:
        log_error(e, "Error while validating purchase arguments.")
        print(f"Ошибка: {e}")
        return 1
    except ZeroDivisionError as e:
        log_error(e, "Error while calculating discount.")
        print("Ошибка: деление на ноль при расчёте скидки.")
        return 1
    except Exception as e:
        log_error(e, "Unexpected error during purchase calculation.")
        print("Произошла непредвиденная ошибка. Подробности в errors.log.")
        return 1


if __name__ == "__main__":
    sys.exit(main())