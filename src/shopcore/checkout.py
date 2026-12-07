from shopcore.models import CartItem
from shopcore.pricing import calculate_total
from shopcore.discounts import apply_discount
from shopcore.shipping import calculate_shipping


def calculate_checkout_total(cart_items: list[CartItem], discount_code: str) -> float:
    total = calculate_total(cart_items)
    discounted_total = apply_discount(total, discount_code)
    shipping = calculate_shipping(discounted_total)

    return discounted_total + shipping

