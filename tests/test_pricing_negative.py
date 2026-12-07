from shopcore.models import CartItem
from shopcore.pricing import calculate_total


def test_calculate_total_with_negative_price():
    items = [
        CartItem(name="Item 1", price=-10, quantity=2),
        CartItem(name="Item 2", price=5, quantity=3),
    ]

    assert items[0].price == 0.0
    assert calculate_total(items) == 15


def test_calculate_total_with_negative_quantity():
    items = [
        CartItem(name="Item 1", price=10, quantity=-2),
        CartItem(name="Item 2", price=5, quantity=3),
    ]

    assert items[0].quantity == 0
    assert calculate_total(items) == 15