import pytest
from shopcore.models import CartItem
from shopcore.pricing import calculate_total


@pytest.mark.parametrize(
    "price, quantity, expected",
    [
        (10, 2, 20),
        (5, 3, 15),
        (0, 10, 0),
        (2.5, 4, 10),
    ],
)
def test_item_subtotal(price, quantity, expected):
    item = CartItem(name="Testartikel", price=price, quantity=quantity)
    assert calculate_total([item]) == expected