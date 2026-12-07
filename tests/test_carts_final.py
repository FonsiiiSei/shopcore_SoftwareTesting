import pytest
from shopcore.models import CartItem
from shopcore.checkout import calculate_checkout_total

@pytest.fixture
def cart_items(): 
    return [
        CartItem(name="Tastatur", price=32, quantity=2),
        CartItem(name="Maus", price=16, quantity=1),
    ]

def test_cart_items_total(cart_items):
    assert calculate_checkout_total(cart_items, "SAVE10") == pytest.approx(72.0)

def test_cart_items_total_without_discount(cart_items):
    assert calculate_checkout_total(cart_items, "wech") == pytest.approx(80.0)