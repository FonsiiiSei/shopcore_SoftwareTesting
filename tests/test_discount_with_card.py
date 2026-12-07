import pytest
from shopcore.models import CartItem
from shopcore.pricing import calculate_total
from shopcore.discounts import apply_discount


@pytest.mark.parametrize("code", ["SAVE10", "save10"])
def test_calculate_total_then_apply_discount(code):
    items = [
        CartItem(name="Tastatur", price=32, quantity=2),
        CartItem(name="Maus", price=16, quantity=1),
    ]

    total = calculate_total(items)
    assert total == 80

    discounted_total = apply_discount(total, code)
    assert discounted_total == pytest.approx(72)