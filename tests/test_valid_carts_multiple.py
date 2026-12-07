import pytest

from shopcore.models import CartItem
from shopcore.pricing import calculate_total


@pytest.mark.parametrize(
    "items, expected",
    [
        pytest.param(
            [
                CartItem(name="Tasse", price=10, quantity=2),
                CartItem(name="Teller", price=5, quantity=3),
            ],
            35,
            id="mehrere-positionen",
        ),
        pytest.param(
            [
                CartItem(name="Tasse", price=-20, quantity=2),
                CartItem(name="Teller", price=5, quantity=3),
            ],
            15,
            id="mehrere_positionen_mit_negativ",
        ),
    ],
)
def test_calculate_total_for_carts(items, expected):
    assert calculate_total(items) == expected