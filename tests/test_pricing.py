from shopcore.models import CartItem
from shopcore.pricing import calculate_total


def test_calculate_total():
    items = [
        CartItem(name="Item 1", price=10, quantity=2),
        CartItem(name="Item 2", price=5, quantity=3),
    ]

    result = calculate_total(items)

    assert result ==  35

    