"""Расчёт стоимости покупки с учётом скидки.

Скидка: >= 15000 -> 15%, >= 10000 -> 10%, >= 5000 -> 5%, иначе 0%.
"""

DISCOUNT_RULES = [
    (15000, 15),
    (10000, 10),
    (5000, 5),
]


def discount_percent(total: float) -> int:
    """Возвращает процент скидки по сумме покупки."""
    for threshold, percent in DISCOUNT_RULES:
        if total >= threshold:
            return percent
    return 0


def calculate_purchase(price: float, quantity: int, discount: float | None = None,
                       currency: str = "RUB") -> dict:
    """Считает стоимость покупки.

    Параметры:
        price    — цена за единицу (> 0)
        quantity — количество (> 0)
        discount — явный процент скидки; если None, применяются правила
        currency — код валюты

    Возвращает dict с полями: product, price, quantity, total,
    discount, discount_amount, final_price, currency.

    Бросает ValueError при некорректных данных.
    """
    if price <= 0:
        raise ValueError("Price must be positive.")
    if quantity <= 0:
        raise ValueError("Quantity must be positive.")
    if discount is None:
        discount = discount_percent(price * quantity)
    if not (0 <= discount <= 100):
        raise ValueError("Discount must be between 0 and 100.")
    if not currency or not currency.strip():
        raise ValueError("Currency must be a non-empty string.")

    total = price * quantity
    discount_amount = total * discount / 100
    final_price = total - discount_amount

    return {
        "price": price,
        "quantity": quantity,
        "total": total,
        "discount": discount,
        "discount_amount": discount_amount,
        "final_price": final_price,
        "currency": currency.upper(),
    }